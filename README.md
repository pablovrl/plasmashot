# PlasmaShot

PlasmaShot is a screenshot tool for KDE Plasma on Wayland. It captures your screen through the desktop portal and opens the result in an editor. It runs on demand, so you can launch it from a terminal or bind it to a keyboard shortcut in KDE Plasma.

## Requirements

The current target is Fedora KDE Plasma on Wayland (x86-64).

```sh
sudo dnf install SDL3 libwayland-client systemd-libs \
  xdg-desktop-portal xdg-desktop-portal-kde
```

Blood is required to build the project from source. It is not required to run the compiled executable.

## Build and run

From the project directory, using Blood 0.0.20:

```sh
blood build --release -o plasmashot
./plasmashot
```

By default, the program saves the screenshot as `capture-<id>.png` in the current directory. To specify an output path:

```sh
./plasmashot "$HOME/capture.png"
```

## Install for your user

After building the executable:

```sh
mkdir -p "$HOME/.local/bin"
install -m 755 ./plasmashot "$HOME/.local/bin/plasmashot"
```

## Set up a keyboard shortcut

In KDE Plasma's shortcut settings, add a command that points to the full path of the installed executable, for example `/home/yourname/.local/bin/plasmashot`. To choose where the screenshot is saved, pass an absolute PNG path as the argument.

## Troubleshooting

To check whether the screenshot portal is reachable from your desktop session, run:

```sh
./plasmashot --portal-version
```

## License

PlasmaShot is licensed under the [MIT License](LICENSE). The RPM also includes
license notices for bundled Blood code.
