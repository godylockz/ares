# Ares

Ares provides two .NET Framework 4.8 callback relays for authorized Windows
labs. `ares_relay.exe` starts a `cmd.exe` session under its current token.
`ares_system_relay.exe` attempts to obtain a SYSTEM token through SigmaPotato
when its current token has `SeImpersonatePrivilege`; if token capture fails,
it starts the session under its current token. Always verify the shell identity.

Build on a host with `dotnet` and Git by running `./build.sh`. The script fetches
SigmaPotato at the commit in the script into ignored `vendor/`, then builds
both executables locally. Binaries are ignored by Git. [Third-party
notices](THIRD_PARTY_NOTICES.md) identify SigmaPotato and the build-only
framework reference package.
Run `python3 -m unittest discover -s tests` after the build to check the
binary configuration field.

## Consumer contract

Each executable contains exactly one 64-byte `0xA5` field. Before loading it,
the consumer replaces that field with ASCII `HOST`, a NUL byte, and decimal
`PORT`, then NUL pads the rest. The replacement must be shorter than 64 bytes.
The executable starts the callback on a background thread, so the host process
must remain alive while the shell is in use. With Ncat in single-connection
listen mode, a second listener can bind port 4444 after the first shell
connects, even while that shell remains open. Start the second listener before
launching the second relay; `--keep-open` uses a different listening behavior.

Consumers should pin an Ares commit and build it before use. Changes to this
field or the binary names require coordinated consumer updates. Ares does not
contain target credentials or callback configuration.

## In-band SYSTEM command

The SYSTEM relay also exposes `AresRelay.R(string command)` for consumers that
already execute .NET code but cannot receive a TCP callback. It accepts one
printable ASCII command of at most 64 characters, attempts to obtain a SYSTEM
token, and returns `ARES_SYSTEM:` followed by bounded output. It returns
`ARES_ERROR:` on token or process failure and never falls back to the caller's
identity in this mode. The command is limited to 20 seconds; the response may
take longer while the token is acquired. A consumer must verify the result
marker before reporting SYSTEM execution. The executable also accepts
`--offline <base64-command>` for a local process invocation of the same mode.
Command-line arguments can be visible in process listings.

Use only on systems you own or are authorized to test.
