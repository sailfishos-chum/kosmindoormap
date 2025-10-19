%global pkgname kosmindoormap
%global kde_version 25.08.2
%global kf6_version 6.18.0

Name:       kde-kosmindoormap
Release:    1%{?dist}
Version:    25.08.2
License:    ASL-2.0 and BSD-3-Clause and CC0-1.0 and LGPLv2+
Summary:    OSM multi-floor indoor map renderer
Url:        https://invent.kde.org/libraries/kosmindoormap
Source0:    %{name}-%{version}.tar.bz2

Provides: %{pkgname} = %{version}-%{release}

BuildRequires: kf6-extra-cmake-modules >= %kf6_version
BuildRequires: gcc-c++
BuildRequires: kf6-rpm-macros

# Required:
BuildRequires: flex
BuildRequires: bison

BuildRequires: pkgconfig(zlib)

BuildRequires: kf6-ki18n-devel
BuildRequires: kde-kopeninghours-devel
BuildRequires: pkgconfig(Qt6Core)
#BuildRequires: qt6-qtbase-devel
BuildRequires: qt6-qtbase-private-devel
BuildRequires: qt6-qttools

BuildRequires: kf6-kirigami-addons-devel

# Optional:
BuildRequires: pkgconfig(protobuf)
BuildRequires: protobuf-lite

BuildRequires: pkgconfig(xkbcommon)

BuildRequires: kf6-kcoreaddons-devel
BuildRequires: kf6-kconfig-devel

BuildRequires: pkgconfig(Qt6Network)
BuildRequires: pkgconfig(Qt6DBus)
BuildRequires: pkgconfig(Qt6Qml)
BuildRequires: pkgconfig(Qt6Quick)
BuildRequires: pkgconfig(Qt6Gui)

# Recommended:
BuildRequires: kde-kpublictransport-devel
BuildRequires: pkgconfig(egl)
#BuildRequires: pkgconfig(recastnavigation)
#BuildRequires: kf6-service-devel
#BuildRequires: osmtools-devel

%description
%{summary}.

%package devel
Summary: Development files for %{name}
License: BSD and CC0-1.0 and LGPLv2+ and MIT and ODbL-1.0
Requires: %{name}%{?_isa} = %{version}-%{release}
Provides: %{pkgname}-devel = %{version}-%{release}

%description devel
%{summary}.

%prep
%autosetup -p1 -n %{name}-%{version}/upstream

%build
%cmake_kf6
%cmake_build

%install
%cmake_install

%find_lang %{pkgname}

%files -f %{pkgname}.lang
%license LICENSES/*
%{_datadir}/locale/*/*/*.mo
%{_kf6_datadir}/qlogging-categories6/*categories
%{_libdir}/libKOSM.so.*
%{_libdir}/libKOSMIndoorMap.so.*
%{_libdir}/libKOSMIndoorRouting.so.*
%{_kf6_qmldir}/org/kde/osm/
%{_kf6_qmldir}/org/kde/kosmindoormap/
%{_kf6_qmldir}/org/kde/kosmindoorrouting/

%files devel
%{_includedir}/KOSM/
%{_includedir}/kosm/
%{_includedir}/KOSMIndoorMap/
%{_includedir}/kosmindoormap/
%{_includedir}/KOSMIndoorRouting/
%{_includedir}/kosmindoorrouting/
%{_includedir}/kosmindoormap_version.h
%{_libdir}/cmake/KOSMIndoorMap/
%{_libdir}/libKOSM.so
%{_libdir}/libKOSMIndoorMap.so
%{_libdir}/libKOSMIndoorRouting.so
