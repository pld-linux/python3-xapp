%define		module	xapp
Summary:	Python 3 XApp library
Summary(pl.UTF-8):	Biblioteka XApp dla Pythona 3
Name:		python3-%{module}
Version:	3.0.6
Release:	2
License:	LGPL v2+
Group:		Libraries/Python
#Source0Download: https://github.com/linuxmint/python3-xapp/tags
Source0:	https://github.com/linuxmint/python3-xapp/archive/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	be44f3dc8acc15ef43131566cbf0499f
URL:		https://github.com/linuxmint/python3-xapp/
BuildRequires:	gettext-tools
BuildRequires:	meson >= 0.47.0
BuildRequires:	ninja >= 1.5
BuildRequires:	python3-modules >= 1:3.2
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.042
Requires:	python3-psutil
Requires:	python3-pygobject3 >= 3.0
Requires:	python3-xapps-overrides >= 1.0
# gir modules
Requires:	xapps-libs >= 1.0
Requires:	gtk+3 >= 3.0
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Python 3 XApp library.

%description -l pl.UTF-8
Biblioteka XApp dla Pythona 3.

%prep
%setup -q

%build
%meson

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%py3_comp $RPM_BUILD_ROOT%{py3_sitescriptdir}
%py3_ocomp $RPM_BUILD_ROOT%{py3_sitescriptdir}

# not supported by glibc (as of 2.44)
%{__rm} -r $RPM_BUILD_ROOT%{_localedir}/ie

%find_lang python-xapp

%clean
rm -rf $RPM_BUILD_ROOT

%files -f python-xapp.lang
%defattr(644,root,root,755)
%doc debian/{changelog,copyright}
%{py3_sitescriptdir}/xapp
