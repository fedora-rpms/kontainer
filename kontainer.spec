%global app_id io.github.DenysMb.Kontainer

Name:           kontainer
Version:        1.7.0
Release:        1%{?dist}
Summary:        KDE application for managing Distrobox and Kapsule containers

# The MIT-licensed .clang-format is only used for source formatting.
License:        GPL-3.0-or-later AND CC0-1.0
URL:            https://github.com/DenysMb/Kontainer
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/Kontainer-%{version}.tar.gz

BuildRequires:  cmake >= 3.20
BuildRequires:  extra-cmake-modules >= 6.0
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  kf6-rpm-macros
BuildRequires:  make
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6IconThemes)
BuildRequires:  cmake(KF6KIO)
BuildRequires:  cmake(KF6Kirigami)
BuildRequires:  cmake(KF6KirigamiAddons)
BuildRequires:  cmake(KF6QQC2DesktopStyle)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6Test)
BuildRequires:  cmake(Qt6Widgets)

# The test suite discovers dbus-run-session and qmltestrunner at configure time.
BuildRequires:  appstream
BuildRequires:  dbus-daemon
BuildRequires:  desktop-file-utils
BuildRequires:  google-noto-sans-vf-fonts

Requires:       distrobox
# These modules are imported from QML embedded in the executable.
Requires:       kf6-kirigami%{?_isa}
Requires:       kf6-kirigami-addons%{?_isa}
Requires:       kf6-qqc2-desktop-style%{?_isa}

%description
Kontainer is a Kirigami application for creating and managing Distrobox
containers. It can open terminals, install local packages and export
applications to the host desktop. It also detects Kapsule at runtime.

%prep
%autosetup -n Kontainer-%{version}

%conf
%cmake_kf6 \
    -DBUILD_TESTING:BOOL=ON \
    -DQML_TEST_RUNNER:FILEPATH=%{_qt6_bindir}/qmltestrunner

%build
%cmake_build

%install
%cmake_install
# Upstream installs the translated desktop entry with install(PROGRAMS).
chmod 0644 %{buildroot}%{_datadir}/applications/%{app_id}.desktop
%find_lang %{name}

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{app_id}.desktop
appstreamcli validate --no-net %{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml
%ctest

%files -f %{name}.lang
%license LICENSES/GPL-3.0-or-later.txt LICENSES/CC0-1.0.txt
%doc README.md
%{_bindir}/%{name}
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/icons/hicolor/scalable/apps/%{app_id}.svg
%{_metainfodir}/%{app_id}.metainfo.xml

%changelog
* Tue Dec 29 2026 Codex <codex@openai.com> - 1.7.0-1
- Package Kontainer with system Qt 6 and KDE Frameworks 6 for Fedora.
