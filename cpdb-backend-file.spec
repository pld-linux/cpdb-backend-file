Summary:	File Common Print Dialog Backend
Summary(pl.UTF-8):	Backend plikowy dla CPDB (wspólnych okien dialogowych drukowania)
Name:		cpdb-backend-file
Version:	2.0
%define	subver	b5
%define	rel	1
Release:	0.%{subver}.%{rel}
License:	MIT
Group:		Libraries
#Source0Download: https://github.com/OpenPrinting/cpdb-backend-file/releases
Source0:	https://github.com/OpenPrinting/cpdb-backend-file/archive/%{version}%{subver}/%{name}-%{version}%{subver}.tar.gz
# Source0-md5:	0845f01768075255787ea4976947f673
URL:		https://github.com/OpenPrinting/cpdb-backend-file
BuildRequires:	autoconf >= 2.69
BuildRequires:	automake
BuildRequires:	cpdb-libs-devel >= 2.0-0.b5
BuildRequires:	cpdb-libs-devel < 2.0-0.b6
BuildRequires:	glib2-devel >= 2.0
BuildRequires:	pkgconfig
Requires:	cpdb-libs >= 2.0-0.b5
Requires:	cpdb-libs < 2.0-0.b6
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This package contains the File Common Print Dialog Backend. This
backend manages and provides information about printing to a file
via the printing dialog.

%description -l pl.UTF-8
Ten pakiet zawiera backend plikowy dla CPDB (Common Printing Dialog
Backends - wspólnych backendów okien dialogowych drukowania). Ten
backend zarządza i dostarcza informacje o drukowaniu do pliku.

%prep
%setup -q -n %{name}-%{version}%{subver}

install -d build-aux

%build
%{__aclocal}
%{__autoconf}
%{__automake}
%configure

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE.md README.md
%attr(755,root,root) %{_libdir}/print-backends/file
%{_datadir}/dbus-1/services/org.openprinting.Backend.FILE.service
