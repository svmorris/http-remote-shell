# http-remote-shell – Usage Guide

## Overview
- Client–server tool over HTTP for remote command execution and file download.
- Server: Flask on the remote machine. Client: CLI that sends requests and prints outputs.
- Built executables: `dist/client.exe`, `dist/server.exe`.

## Server
- Run: `python server.py 42068` or `dist/server.exe 42068`
- Listens on `0.0.0.0:<port>` and serves:
  - `POST /send` with JSON `{ pass, cwd, com }`
  - `POST /download` with JSON `{ pass, path }`
  - `POST /list` with JSON `{ pass, path }`
- Output decoding uses system code page with replacement to prevent Unicode decode errors.

## Authentication
- The client sends a SHA-256 hex digest string.
- Server expects the digest: `69ada40887a2d807f9796aaa5db4874c55e6b3fe0a61190f95986fc4c2596b16` (default in this repo).
- Client options:
  - `--pass-digest <sha256 hex>` to send the digest directly.
  - `--pass-plain <plaintext>` to hash locally and send the digest.

## Client Executable
- Path: `dist/client.exe`
- Noninteractive flags:
  - `--cmd "<command>"` to execute once and exit with remote return code.
  - `--cwd "<path>"` to set remote working directory (`c:\` for Windows, `/` for Linux).
  - `--pass-digest` or `--pass-plain` (see Authentication).
- Positional parameters (when not using flags): `host_os address port [cmd] [cwd] [pass_digest] [pass_plain]`.
- Settings persistence: client saves `host_os`, `address`, and `port` to `~/.http_remote_shell/config.json` and loads them if not provided.

### Examples
- Windows remote CMD:
  - `client.exe win 192.168.0.22 42068 --cmd "dir" --cwd "c:\" --pass-digest "69ada4...b16"`
- Windows remote PowerShell:
  - `client.exe win 192.168.0.22 42068 --cmd "powershell -NoProfile -Command Get-ChildItem -Force" --cwd "c:\" --pass-digest "69ada4...b16"`
- Linux remote:
  - `client.exe linux 192.168.0.22 42068 --cmd "ls -la" --cwd "/" --pass-digest "69ada4...b16"`

## Batch Wrapper – client-run.bat
- Path: `client-run.bat`
- Purpose: simplify usage and parameter passing from CMD.
- Reads optional `.env` next to the script: `client.env` with lines like:
  - `IP=192.168.0.22`
  - `PORT=42068`
  - `HOST_OS=win`
  - `DIGEST=69ada40887a2d807f9796aaa5db4874c55e6b3fe0a61190f95986fc4c2596b16`
  - `CWD=c:\`
- Defaults (if not in env or `.env`): `IP=192.168.0.22`, `PORT=42068`, `HOST_OS=win`, `DIGEST=...`.
- Pass-through of any extra CLI args to `client.exe`.
- PowerShell helper:
  - Use `--ps "Get-ChildItem -Force"` to run PowerShell via the wrapper.
  - The wrapper transforms `--ps "..."` into `--cmd "powershell -NoProfile -Command ..."`.

### Examples (CMD)
- With environment overrides inline:
  - `cmd /c "set IP=127.0.0.1&& set PORT=42068&& set DIGEST=69ada4...b16&& client-run.bat --cmd ver"`
- Using `.env`:
  - Create `client.env` next to `client-run.bat` as above.
  - `client-run.bat --cmd "dir"`
- PowerShell command via wrapper:
  - `client-run.bat --ps "Get-ChildItem -Force" --cwd "c:\"`

## PowerShell Wrapper – client-run.ps1
- Path: `client-run.ps1`
- Parameters:
  - `-Ip`, `-Port`, `-HostOs`, `-Digest`
  - `-Cmd` for direct command
  - `-PsCommand` for PowerShell command (auto-wrapped as `powershell -NoProfile -Command ...`)
  - `-Cwd` for working directory
  - Remaining args are passed through to `client.exe`
- Reads optional `.env` (`client.env`) in the script directory with the same keys as the batch wrapper.

### Examples (PowerShell)
- Inline:
  - `.\client-run.ps1 -Ip 127.0.0.1 -Port 42068 -Digest '69ada4...b16' -Cmd 'ver' -Cwd 'c:\'`
- PowerShell command:
  - `.\client-run.ps1 -Ip 127.0.0.1 -Port 42068 -Digest '69ada4...b16' -PsCommand 'Get-ChildItem -Force' -Cwd 'c:\'`
- Using `.env` only:
  - Place `client.env` next to the script and run `.\client-run.ps1 -PsCommand 'Get-ChildItem'`

## Tips
- If you see garbled characters, it’s from code pages; the server replaces undecodable bytes, and the client prints as-is. Use PowerShell’s `Out-File -Encoding utf8` or `chcp 65001` on the remote if you need UTF-8.
- Hanging programs (editors, interactive shells) won’t work; outputs are collected after process exit.
- Firewall must allow TCP on the chosen port.

## Troubleshooting
- 500 on `/send`: ensure server uses the updated decode logic; restart server.
- “other error” in client: check `crash_report` for the raw response, and confirm you’re sending correct auth digest and cwd.
- NotADirectoryError: verify `--cwd` is a valid directory on the remote.
