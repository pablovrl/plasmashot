Name:           plasmashot
Version:        0.1.0
Release:        1%{?dist}
Summary:        Screenshot tool for KDE Plasma on Wayland
# PlasmaShot is MIT; Blood's bundled DEFLATE code also carries BSD-3-Clause.
License:        MIT AND BSD-3-Clause
Source0:        %{name}-%{version}-linux-x86_64.tar.gz
ExclusiveArch:  x86_64

Requires:       xdg-desktop-portal
Requires:       xdg-desktop-portal-kde

# The source archive contains an already stripped release executable.
%global debug_package %{nil}

%description
PlasmaShot captures your screen through the desktop portal and opens the
screenshot in an editor. It runs on demand from the terminal or the
KDE Plasma application menu.

%prep
%setup -q

%install
install -Dpm 0755 plasmashot %{buildroot}%{_bindir}/plasmashot
install -Dpm 0644 plasmashot.desktop %{buildroot}%{_datadir}/applications/plasmashot.desktop

%files
%license LICENSE BLOOD-LICENSE THIRD-PARTY-NOTICES.md UNICODE-LICENSE.txt
%{_bindir}/plasmashot
%{_datadir}/applications/plasmashot.desktop
