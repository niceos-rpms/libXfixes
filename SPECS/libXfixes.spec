%bcond_with     32bit

Name:           libXfixes
Version:        6.0.1
Release:        1%{?dist}
Summary:        The Xfixes library provides an interface to the X11 extension for fixing screen regions
Summary(ru):    Библиотека Xfixes предоставляет интерфейс для расширения X11, которое позволяет исправлять регионы экрана
License:        MIT
URL:            http://www.x.org
Source0:        http://ftp.x.org/pub/individual/lib/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  libXext-devel
BuildRequires:  proto
BuildRequires:  util-macros

Requires:       libX11
Requires:       libXext

Provides:       pkgconfig(xfixes)

%description
libXfixes provides an Xlib-compatible interface to the X Fixes extension. It is
used for operations such as managing cursor images and tracking or manipulating
screen regions.

%description -l ru
libXfixes предоставляет Xlib-совместимый интерфейс к расширению X Fixes. Она
используется для операций, таких как управление изображениями курсора, а также
отслеживание и управление регионами экрана.

%package devel
Summary:        Development files for libXfixes library
Summary(ru):    Разработка приложений с использованием библиотеки libXfixes
Requires:       %{name} = %{version}-%{release}
Requires:       libXext-devel

%description -n %{name}-devel
The %{name}-devel package contains headers and development files required to
build applications that use libXfixes.

%description -l ru -n %{name}-devel
Подпакет %{name}-devel содержит заголовочные файлы и файлы разработки,
необходимые для сборки приложений, использующих библиотеку libXfixes.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_libdir}/*.so.*

%files devel
%defattr(-,root,root)
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/
%{_datadir}/*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 6.0.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
