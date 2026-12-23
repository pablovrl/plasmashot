# PlasmaShot

PlasmaShot is a screenshot tool for KDE Plasma on Wayland. It captures your screen through the desktop portal and opens the result in an editor. It runs on demand, so you can launch it from a terminal or bind it to a keyboard shortcut in KDE Plasma.

## Install on Fedora

The [v0.1.0 release](https://github.com/pablovrl/plasmashot/releases/tag/v0.1.0)
provides an RPM for Fedora 45 KDE Plasma on Wayland (x86-64):

```sh
sudo dnf install https://github.com/pablovrl/plasmashot/releases/download/v0.1.0/plasmashot-0.1.0-1.fc45.x86_64.rpm
```

DNF installs any missing dependencies. After installation, open **PlasmaShot**
from the KDE application menu or run `plasmashot` in a terminal.

## Build from source

Install the runtime dependencies on Fedora:

```sh
sudo dnf install SDL3 libwayland-client systemd-libs \
  xdg-desktop-portal xdg-desktop-portal-kde
```

From the project directory, build and run with Blood 0.0.20:

```sh
blood build --release -o plasmashot
./plasmashot
```

By default, the program saves the screenshot as `capture-<id>.png` in the current directory. To specify an output path:

```sh
./plasmashot "$HOME/capture.png"
```

## Install a local build for your user

After building the executable:

```sh
mkdir -p "$HOME/.local/bin"
install -m 755 ./plasmashot "$HOME/.local/bin/plasmashot"
```

## Set up a keyboard shortcut

In KDE Plasma's shortcut settings, add `/usr/bin/plasmashot` as the command if
you installed the RPM. For a local build, use the full path to the executable,
for example `/home/yourname/.local/bin/plasmashot`. To choose where the screenshot
is saved, pass an absolute PNG path as the argument.

## Troubleshooting

To check whether the screenshot portal is reachable from your desktop session, run:

```sh
plasmashot --portal-version
```

If you built the executable without installing it, use `./plasmashot --portal-version` instead.

## License

PlasmaShot is licensed under the [MIT License](LICENSE). The RPM also includes
license notices for bundled Blood code.
