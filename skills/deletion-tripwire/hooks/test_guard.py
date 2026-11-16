#!/usr/bin/env python3
"""Self-check for guard_destructive.py — assert-based, no framework. Run directly."""
import json
import os
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guard_destructive import decide  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
NT = os.name == "nt"


def check(name, got, want):
    verdict = got[0]
    assert verdict == want, f"{name}: want {want}, got {got}"
    print(f"  ok  {name}")


def main():
    ledger = tempfile.mkdtemp(prefix="tripwire-test-")

    # --- destructive: block ---
    check("rm -rf", decide("Bash", "rm -rf /old", ledger), "block")
    check("rm -fr", decide("Bash", "rm -fr ~/x", ledger), "block")
    check("rm --recursive", decide("Bash", "rm --recursive x", ledger), "block")
    check("compound rm -rf", decide("Bash", "cd /tmp && rm -rf cache2", ledger), "block")
    check("git clean -fdx", decide("Bash", "git clean -fdx", ledger), "block")
    check("git reset --hard", decide("Bash", "git reset --hard HEAD~1", ledger), "block")
    check("find -delete", decide("Bash", "find . -name '*.log' -delete", ledger), "block")
    check("find -exec rm", decide("Bash", "find . -name x -exec rm {} \\;", ledger), "block")
    check("shutil.rmtree", decide("Bash", "python -c \"import shutil; shutil.rmtree('x')\"", ledger), "block")
    check("dd of=device", decide("Bash", "dd if=/dev/zero of=/dev/sda", ledger), "block")
    check("Remove-Item -Recurse", decide("PowerShell", "Remove-Item -Recurse -Force C:\\old", ledger), "block")
    check("Remove-Item -r abbrev", decide("PowerShell", "Remove-Item -r C:\\old", ledger), "block")
    check("rm alias -Recurse", decide("PowerShell", "rm -Recurse .\\stale", ledger), "block")
    check("rd /s /q", decide("PowerShell", "rd /s /q C:\\old", ledger), "block")
    check("del /s", decide("PowerShell", "del /s /q folder", ledger), "block")
    check("robocopy /MIR", decide("PowerShell", "robocopy a b /MIR", ledger), "block")
    check("robocopy /PURGE", decide("Bash", "robocopy old new /PURGE", ledger), "block")
    check("format drive", decide("PowerShell", "format D:", ledger), "block")
    check("mkfs", decide("Bash", "mkfs.ext4 /dev/sdb1", ledger), "block")

    # --- benign: allow (the tripwire must stay quiet or it gets tuned out) ---
    check("rm single file", decide("Bash", "rm notes.txt", ledger), "allow")
    check("rm hyphen-r filename", decide("Bash", "rm my-report.txt", ledger), "allow")
    check("git rm --cached hyphen-r path", decide("Bash", 'git rm --cached "skills/deletion-tripwire/x.pyc"', ledger), "allow")
    check("grep -r", decide("Bash", "grep -r foo .", ledger), "allow")
    check("git status", decide("Bash", "git status", ledger), "allow")
    check("git commit hard msg", decide("Bash", 'git commit -m "hard reset lesson"', ledger), "allow")
    check("npm run format", decide("Bash", "npm run format", ledger), "allow")
    check("Remove-Item single", decide("PowerShell", "Remove-Item foo.txt", ledger), "allow")
    check("ls", decide("PowerShell", "Get-ChildItem -Recurse .", ledger), "allow")
    check("-Recurse:$false", decide("PowerShell", "Remove-Item review\\f_hl3 -Force -Recurse:$false", ledger), "allow")

    # --- ephemeral allowlist: single simple target only ---
    check("rm -rf node_modules", decide("Bash", "rm -rf node_modules", ledger), "allow")
    check("rm -rf __pycache__", decide("Bash", "rm -rf src/__pycache__", ledger), "allow")
    check("node_modules plus more", decide("Bash", "rm -rf node_modules /home", ledger), "block")
    check("node_modules compound", decide("Bash", "rm -rf node_modules && rm -rf /etc", ledger), "block")
    check("ephemeral: target smuggled in a flag value",
          decide("PowerShell", "Remove-Item -Recurse -Path:C:\\Users\\me\\* -Exclude node_modules", ledger), "block")

    # --- approval token + ledger ---
    fresh_id = "20260719-120000-test"
    with open(os.path.join(ledger, fresh_id + ".md"), "w") as f:
        f.write("test entry")
    check("token + fresh ledger", decide("Bash", f"rm -rf /old  # tripwire-approved:{fresh_id}", ledger), "allow")
    check("token, no ledger file", decide("Bash", "rm -rf /old  # tripwire-approved:nope", ledger), "block")
    stale_id = "20260719-000000-stale"
    stale_path = os.path.join(ledger, stale_id + ".md")
    with open(stale_path, "w") as f:
        f.write("stale entry")
    old = time.time() - 3600
    os.utime(stale_path, (old, old))
    check("token + stale ledger", decide("Bash", f"rm -rf /old  # tripwire-approved:{stale_id}", ledger), "block")

    # =====================================================================================
    # 2026-11-16: the two narrow ways through. Each is a whole SHAPE; everything else blocks.
    # =====================================================================================

    # --- way through 2: a pure file write (the whole command is one quoted-tag cat heredoc) ---
    check("write: cat heredoc prose",
          decide("Bash", "cat >> notes.md <<'EOF'\nwe ran rm -rf build yesterday\nEOF", ledger), "allow")
    check("write: cd then cat heredoc",
          decide("Bash", "cd /c/Temp/x && cat > \"run notes.md\" <<'EOF'\nrm -rf /old is what broke it\nEOF\n", ledger), "allow")
    check("write: tag first, file second",
          decide("Bash", "cat <<'EOF' > notes.md\nrm -rf build\nEOF", ledger), "allow")
    for name, cmd in {
        "a command after the heredoc": "cat > n.md <<'EOF'\nhello\nEOF\nrm -rf /old",
        "written then run": "cat > x.sh <<'EOF'\nrm -rf /old\nEOF\nbash x.sh",
        "piped to a shell": "cat <<'EOF' | bash\nrm -rf /old\nEOF",
        "bash heredoc": "bash <<'EOF'\nrm -rf /old\nEOF",
        "unquoted tag expands $(...)": "cat > notes.txt <<EOF\n$(rm -rf /old)\nEOF",
        "tag split by quotes": "cat <<E\"OF\" >notes.txt\nEOF\nrm -rf /old\nE",
        "tag with a dash": "cat <<E-OF >notes.txt\nE-OF\nrm -rf /old\nE",
        "heredoc marker inside a comment": "cat /dev/null > notes.txt # <<X\nrm -rf /old\nX",
        "continued line hides the pipe": "cat <<'EOF' \\\n| sh\nrm -rf /old\nEOF",
        "process substitution as the file": "tee >(sh) <<'EOF'\nrm -rf /old\nEOF",
        "early terminator, live line after": "cat > n.md <<'EOF'\nhello\nEOF\nrm -rf /old\nEOF",
        "python heredoc editing text": "python - <<'EOF'\ns = 'never rm -rf blindly'\nEOF",
        "python -c with a quote trick": "python -c 'print(1)\\' ; rm -rf /old ; echo ''",
        "python -c command substitution": "python -c \"$(rm -rf /old)\"",
        "py inside a path, then bash -c": "PYTHONPATH=lib/py bash -c \"rm -rf /old\"",
        "python from os import system": "python -c \"from os import system; system('rm -rf /old')\"",
        "python output piped to sh": "python -c \"print('rm -rf /old')\" | sh",
        # second attack round: a backslash in the file or folder name changes what bash parses
        "backslash turns the heredoc into a redirect": "cat > foo\\<<'T'\nrm -rf /old\nT",
        "backslash joins the next line": "cat <<'T' > foo\\\n; rm -rf /old\nT",
        "escaped quote runs into the body": "cat > \"a\\\" <<'T'\n\"; rm -rf /old; echo \nT",
        "escaped quote in the cd folder": "cd \"x\\\" && cat > f <<'T'\n\"; rm -rf /old; echo \nT",
        "header split over two lines": "cat >\nnotes.md <<'T'\nrm -rf /old\nT",
    }.items():
        check("write hole: " + name, decide("Bash", cmd, ledger), "block")
    check("ephemeral hole: command substitution in the target",
          decide("Bash", "rm -rf $(rm${IFS}-rf${IFS}/old)/node_modules", ledger), "block")
    check("ephemeral hole: backticks in the target",
          decide("Bash", "rm -rf `rm${IFS}-rf${IFS}/old`/node_modules", ledger), "block")
    check("ephemeral hole: second line", decide("Bash", "rm -rf node_modules\nrm -rf /", ledger), "block")
    # third attack round: the shortcut never checked WHICH command it was shortening
    check("ephemeral hole: find deletes the current folder", decide("Bash", "find -delete -name node_modules", ledger), "block")
    check("ephemeral hole: find -o -delete", decide("Bash", "find -name node_modules -o -delete", ledger), "block")
    check("ephemeral hole: git clean with a pathspec", decide("Bash", "git clean -fdx node_modules", ledger), "block")
    check("ephemeral: Remove-Item still allowed", decide("PowerShell", "Remove-Item -Recurse -Force node_modules", ledger), "allow")

    # a padded command must not make the patterns crawl (a hook that times out may let the command run)
    started = time.time()
    check("slow input: long padding still blocks", decide("Bash", "echo " + "rm " * 30000 + "; rm -rf /old", ledger), "block")
    check("slow input: long padding, benign", decide("Bash", "echo " + "del " * 30000, ledger), "allow")
    assert time.time() - started < 5, f"patterns too slow on padded input: {time.time() - started:.1f}s"
    print("  ok  slow input: under 5 s")

    # --- way through 1: a scratch delete (first in the command, full literal paths, no links) ---
    scratch = os.path.realpath(tempfile.mkdtemp(prefix="tripwire-scratch-"))
    roots = (scratch,)
    victim = os.path.join(scratch, "frames")
    os.makedirs(os.path.join(victim, "sub"))
    open(os.path.join(victim, "sub", "a.png"), "w").close()
    spaced = os.path.join(scratch, "two words")
    os.makedirs(spaced)
    elsewhere = os.path.realpath(tempfile.mkdtemp(prefix="tripwire-outside-"))   # NOT a scratch root here

    def fwd(p):                      # the spelling bash uses: /c/x on Windows, the path itself elsewhere
        return ("/" + p[0].lower() + p[2:].replace("\\", "/")) if NT else p

    def sc(tool, command):
        return decide(tool, command, ledger, scratch_roots=roots)

    V, OUT, S = fwd(victim), fwd(elsewhere), fwd(scratch)
    check("scratch: bash, literal path", sc("Bash", f"rm -rf {V}"), "allow")
    check("scratch: bash, quoted, stderr hidden", sc("Bash", f"rm -rf \"{V}\" 2>/dev/null"), "allow")
    check("scratch: bash, quoted path with a space", sc("Bash", f"rm -rf \"{fwd(spaced)}\""), "allow")
    check("scratch: bash, two targets", sc("Bash", f"rm -rf {V} \"{fwd(spaced)}\""), "allow")
    check("scratch: bash, target already gone", sc("Bash", f"rm -rf {S}/nope\n"), "allow")
    if NT:
        check("scratch: PowerShell, literal path",
              sc("PowerShell", f"Remove-Item -Recurse -Force {victim} -ErrorAction SilentlyContinue"),
              "allow")
        check("scratch: PowerShell, quoted", sc("PowerShell", f"Remove-Item \"{spaced}\" -Recurse -Force"), "allow")
        check("scratch: bash, C:/ spelling", sc("Bash", f"rm -rf {victim.replace(chr(92), '/')}"), "allow")

    blocks = {
        "the root itself": ("Bash", f"rm -rf {S}"),
        "anything after it: next statement": ("Bash", f"rm -rf {V}; mkdir -p {V}"),
        "anything after it: a pipe racing the delete": ("Bash", f"rm -rf {V} | cmd //c mklink //J x y"),
        "anything after it: second line": ("Bash", f"rm -rf {V}\necho done"),
        "flag and target on separate lines": ("Bash", f"rm -rf\n{V}"),
        "PowerShell: pipeline argument makes a link first": ("PowerShell", f"Remove-Item -Recurse -Force {victim} | Out-File (New-Item -ItemType Junction -Path {victim}\\j -Target C:\\Users\\me\\Documents)"),
        "PowerShell: anything after it": ("PowerShell", f"Remove-Item -Recurse -Force {victim}; 'done'"),
        "outside every root": ("Bash", f"rm -rf {OUT}"),
        "one inside, one outside": ("Bash", f"rm -rf {V} {OUT}"),
        "a second delete later": ("Bash", f"rm -rf {V} && rm -rf {OUT}"),
        "git clean later": ("Bash", f"rm -rf {V}; git clean -fdx"),
        "not first: cd before it": ("Bash", f"cd {S} && rm -rf {V}"),
        "not first: echo before it": ("Bash", f"echo hi; rm -rf {V}"),
        "relative target": ("Bash", "rm -rf frames"),
        "variable target": ("Bash", f"D={V}; rm -rf $D"),
        "variable, case trick": ("Bash", f"D={OUT}; d={V}; rm -rf $D"),
        "wildcard": ("Bash", f"rm -rf {V}/*"),
        "wildcard under the root": ("Bash", f"rm -rf {S}/*"),
        "dot-dot": ("Bash", f"rm -rf {V}/../../x"),
        "backslash dot-dot (bash drops the backslashes)": ("Bash", f"rm -rf {V}/.\\./.\\./x"),
        "backslash-escaped dot-dot to the root": ("Bash", f"rm -rf {V}/sub/\\.\\./\\.\\./\\.\\."),
        "line continuation": ("Bash", "rm \\\n -rf /old"),
        "brace expansion": ("Bash", f"rm -rf {V}/{{sub,../../x}}"),
        "half-quoted word": ("Bash", f"rm -rf \"{V}\"/sub"),
        "command substitution": ("Bash", f"rm -rf $(echo {OUT})"),
        "tilde": ("Bash", "rm -rf ~/x"),
        "trailing comment": ("Bash", f"rm -rf {V} # done"),
        "extra word after the targets": ("Bash", f"rm -rf {V} Documents"),
        "hidden folder name": ("Bash", f"rm -rf {S}/.cache"),
        "builtin cd": ("Bash", f"builtin cd {OUT} && rm -rf Documents"),
        "subshell": ("Bash", f"(cd {OUT}\nrm -rf Documents\n)"),
        "invented cd inside a comment": ("Bash", f"echo hi # ; cd {S}\nrm -rf skills"),
        "invented cd inside a heredoc": ("Bash", f"grep -c x <<EOF\ncd {S}\nEOF\nrm -rf skills"),
        "printf -v rebinding": ("Bash", f"D={V}; printf -v D %s {OUT}; rm -rf $D"),
        "no roots configured": None,
        "PowerShell: variable": ("PowerShell", f"$o = '{victim}'; Remove-Item $o -Recurse -Force"),
        "PowerShell: $env:TEMP reassigned": ("PowerShell", "$env:TEMP = 'C:\\Users\\me'; Remove-Item -Recurse -Force $env:TEMP\\Documents"),
        "PowerShell: Push-Location then relative": ("PowerShell", "Push-Location C:\\Users\\me; Remove-Item -Recurse Documents"),
        "PowerShell: piped-in targets": ("PowerShell", "Get-ChildItem C:\\live | Remove-Item -Recurse"),
        "PowerShell: wildcard": ("PowerShell", f"Remove-Item -Recurse -Force {victim}\\*"),
        "PowerShell: link made, then deleted through": ("PowerShell", f"New-Item -ItemType Junction -Path {scratch}\\jj -Target C:\\Users\\me\\Documents; Remove-Item -Recurse -Force {scratch}\\jj\\*"),
        "PowerShell: bash-style path": ("PowerShell", f"Remove-Item -Recurse {V}" if NT else "Remove-Item -Recurse /tmp/x"),
        "PowerShell: -Exclude": ("PowerShell", f"Remove-Item -Recurse {victim} -Exclude keep"),
        "PowerShell: percent variable": ("PowerShell", "Remove-Item %USERPROFILE%\\x -Recurse"),
        "PowerShell: mirror into scratch": ("PowerShell", f"robocopy src {victim} /MIR"),
        "bash command in the PowerShell tool": ("PowerShell", f"rm -rf {V}"),
    }
    for name, case in blocks.items():
        if case is None:
            check("scratch hole: " + name, decide("Bash", f"rm -rf {V}", ledger), "block")
        else:
            check("scratch hole: " + name, sc(*case), "block")

    link = os.path.join(victim, "escape")
    try:
        os.symlink(elsewhere, link, target_is_directory=True)
    except OSError:
        if NT:   # no symlink privilege: a junction needs none
            subprocess.run(["cmd", "/c", "mklink", "/J", link, elsewhere], capture_output=True)
    if os.path.lexists(link):
        got = sc("Bash", f"rm -rf {V}")
        check("scratch: a link inside the target", got, "block")
        assert "link" in got[1], got
        check("scratch: the target IS a link", sc("Bash", f"rm -rf {fwd(link)}"), "block")
    else:
        print("  SKIP scratch link checks (could not create a symlink or junction here)")
    if NT:
        junction = os.path.join(spaced, "j")
        subprocess.run(["cmd", "/c", "mklink", "/J", junction, elsewhere], capture_output=True)
        if os.path.lexists(junction):
            check("scratch: a JUNCTION inside the target", sc("Bash", f"rm -rf \"{fwd(spaced)}\""), "block")

    # the block message teaches the allowed shape when scratch roots exist
    assert "THROWAWAY FOLDER" in sc("Bash", "rm -rf frames")[1]
    assert "THROWAWAY FOLDER" not in decide("Bash", "rm -rf frames", ledger)[1]
    print("  ok  block message names the scratch shape only when roots are configured")

    # --- end-to-end: the real stdin/exit-code hook contract ---
    payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": "rm -rf /old"}})
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "guard_destructive.py"), ledger],
        input=payload, capture_output=True, text=True,
    )
    assert proc.returncode == 2, f"e2e block: want exit 2, got {proc.returncode}"
    assert "TRIPWIRE" in proc.stderr, f"e2e block: stderr missing protocol: {proc.stderr!r}"
    print("  ok  e2e block via stdin (exit 2 + protocol on stderr)")

    payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": "git status"}})
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "guard_destructive.py"), ledger],
        input=payload, capture_output=True, text=True,
    )
    assert proc.returncode == 0, f"e2e allow: want exit 0, got {proc.returncode}"
    print("  ok  e2e allow via stdin (exit 0)")

    payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": f"rm -rf {V}/sub"}})
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "guard_destructive.py"), ledger, scratch],
        input=payload, capture_output=True, text=True,
    )
    assert proc.returncode == 0, f"e2e scratch allow: want exit 0, got {proc.returncode} {proc.stderr[:200]}"
    print("  ok  e2e scratch allow via an extra root argument (exit 0)")

    print("\nAll tripwire checks passed.")


if __name__ == "__main__":
    main()
