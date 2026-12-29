# Kontainer for Fedora

RPM packaging for [Kontainer](https://github.com/DenysMb/Kontainer), a KDE
application for managing Distrobox and Kapsule containers.

## Copr SCM

| Setting | Value |
| --- | --- |
| Clone URL | `https://github.com/fedora-rpms/kontainer.git` |
| Committish | `main` |
| Subdirectory | Leave empty |
| Spec File | `kontainer.spec` |
| Source build method | `make srpm` (`make_srpm`) |
| Chroots | `fedora-44-x86_64`, `fedora-45-x86_64`, `fedora-rawhide-x86_64` |

To prepare the source RPM locally, run this from the checkout root.

```sh
make -f .copr/Makefile srpm spec=kontainer.spec outdir="$PWD/out"
```

The Makefile downloads the release archive from `Source0` and verifies it
against [the SHA-256 manifest](.copr/sources.sha256). Fedora supplies Qt 6,
KDE Frameworks 6 and Kirigami Addons. The binary build runs offline.

## Runtime and tests

The RPM requires Distrobox. Fedora's Distrobox package handles the choice
of Podman or Docker. Kontainer also detects Kapsule when the host provides
its CLI and daemon. Opening a shell requires a configured terminal emulator.

The spec enables upstream tests explicitly because Fedora's `%cmake_kf6`
defaults to `BUILD_TESTING=OFF`. QML tests run offscreen. The Kapsule tests
use private D-Bus sessions and do not require a running Kapsule daemon.
The desktop entry and AppStream metadata are validated in `%check`.

## Updating

Verify the new upstream tag and archive contents, then update `Version`,
reset `Release` to `1%{?dist}` and add a changelog entry. Update the digest
and filename in `.copr/sources.sha256` together. Check the upstream CMake
requirements, QML imports and installed paths before rebuilding the SRPM.
