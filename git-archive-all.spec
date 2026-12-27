Summary:	Python script wrapper for git-archive
Name:		git-archive-all
Version:	1.24.0
Release:	1
License:	MIT
Group:		Development/Tools
Url:		https://github.com/Kentzo/git-archive-all
Source0:	https://github.com/Kentzo/git-archive-all/archive/%{version}/%{name}-%{version}.tar.gz
Patch0:	git-archive-all-1.24.0-fix-python-shebang.patch
BuildRequires:	make
BuildArch:	noarch
Requires:		git-core

%description
This is a python script wrapper for git-archive, allowing to process also the
sub-modules. It Supports for any level of sub-modules tree. It creates an
archive from the current tree state by using:
"git ls-files --cached --full-name --no-empty-directory".
Files from sub-modules are extracted using the same command.

%files
%license LICENSE.txt
%doc CHANGES.rst README.rst
%{_bindir}/%{name}

#-----------------------------------------------------------------------------

%prep
%autosetup -p1
#sed -i 's@^#! /usr/bin/env python$@#! /usr/bin/env python3@' git_archive_all.py


%build
# Nothing to do


%install
%make_install prefix=%{buildroot}%{_prefix}
