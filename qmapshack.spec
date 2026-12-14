#FIXME: without this link fails on znver1
%ifarch %{ix86}
%global optflags %{optflags} -O2
%endif

%define asmjit_commit 0bd5787b54b575ed94bf32ac452153b34385c514
%define blend2d_commit def0d1238c3e5d0983bb848e5676049d829e435b

Summary:	GPS mapping and management tool
Name:		qmapshack
Version:	1.23.0
Release:	1
Group:		Communications
License:	GPLv3+
URL:		https://github.com/Maproom/qmapshack/wiki
Source0:	https://github.com/Maproom/qmapshack/archive/V_%{version}/%{name}-%{version}.tar.gz
# AsmJit has no release. This is the commit 1.23.0 fetches.
Source1:	https://github.com/asmjit/asmjit/archive/%{asmjit_commit}/asmjit-%{asmjit_commit}.tar.gz
# Blend2D commit pinned by 1.23.0, which is release 0.21.2.
Source2:	https://github.com/blend2d/blend2d/archive/%{blend2d_commit}/blend2d-%{blend2d_commit}.tar.gz
Patch0:		qmapshack-1.23.0-skip-empty-desktop.patch

BuildRequires:	cmake
BuildRequires:	ninja
BuildRequires:	git
BuildRequires:	cmake(proj)
BuildRequires:	cmake(Qt6Concurrent)
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6Core5Compat)
BuildRequires:	cmake(Qt6DBus)
BuildRequires:	cmake(Qt6Help)
BuildRequires:	cmake(Qt6LinguistTools)
BuildRequires:	cmake(Qt6Network)
BuildRequires:	cmake(Qt6PrintSupport)
BuildRequires:	cmake(Qt6Qml)
BuildRequires:	cmake(Qt6Sql)
BuildRequires:	cmake(Qt6Svg)
BuildRequires:	cmake(Qt6SvgWidgets)
BuildRequires:	cmake(Qt6UiTools)
BuildRequires:	cmake(Qt6WebEngineWidgets)
BuildRequires:	cmake(Qt6Widgets)
BuildRequires:	cmake(Qt6Xml)
BuildRequires:	pkgconfig(gdal)
BuildRequires:	pkgconfig(libjpeg)
BuildRequires:	routino-devel

Requires:	proj-data

Recommends:	routino
Recommends:	qmaptool

%description
QMapShack provides a versatile tool for GPS maps in GeoTiff format as well as
Garmin's img vector map format. You can also view and edit your GPX tracks.
QMapShack is the successor of QLandkarteGT.

Main features:
 - use of several work-spaces
 - use several maps on a work-space
 - handle data project-oriented
 - exchange data with the device by drag-n-drop

%files
%license LICENSE
%doc changelog.txt
%{_bindir}/%{name}
%{_bindir}/qms_surfacedb
%{_datadir}/%{name}
%{_iconsdir}/hicolor/*/apps/QMapShack.png
%{_datadir}/pixmaps/QMapShack.png
%{_datadir}/applications/%{name}.desktop
%{_docdir}/HTML/qms/
%{_mandir}/man1/%{name}.*
%{_mandir}/man1/qms_surfacedb.*

#---------------------------------------------------------------------------

%package -n qmaptool
Summary:	Create raster maps from paper map scans
Group:		Communications
Requires:	gdal

%description -n qmaptool
This is a tool to create raster maps from paper map scans. QMapTool can be
considered as a front-end to the well-known GDAL package. It complements
QMapShack. Raster maps can also be exported as Garmin IMG.

%files -n qmaptool
%{_bindir}/qmaptool
%{_bindir}/qmt_*
%{_datadir}/qmaptool/
%{_iconsdir}/hicolor/*/apps/QMapTool.png
%{_datadir}/pixmaps/QMapTool.png
%{_datadir}/applications/qmaptool.desktop
%{_docdir}/HTML/QMTHelp.qch
%{_docdir}/HTML/QMTHelp.qhc
%{_mandir}/man1/qmaptool.*
%{_mandir}/man1/qmt_*.*

#---------------------------------------------------------------------------

%prep
# setup keeps only one additional source number, so extract both tarballs here.
%autosetup -p1 -n qmapshack-V_%{version}
tar -xf %{SOURCE1}
tar -xf %{SOURCE2}

%build
%cmake \
	-DBUILD_TESTING:BOOL=OFF \
	-DUPDATE_TRANSLATIONS:BOOL=OFF \
	-DQMS_DOC_MODE:BOOL=OFF \
	-DBLEND2D_NO_INSTALL:BOOL=ON \
	-DFETCHCONTENT_SOURCE_DIR_ASMJIT:PATH=%{_builddir}/qmapshack-V_%{version}/asmjit-%{asmjit_commit} \
	-DFETCHCONTENT_SOURCE_DIR_BLEND2D:PATH=%{_builddir}/qmapshack-V_%{version}/blend2d-%{blend2d_commit} \
	-G Ninja
%ninja_build

%install
%ninja_install -C build
