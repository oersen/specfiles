%global commit 47bd0176018223dd0a7c48d68bd535b88af42dd9
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:           psnake
Version:        0
Release:        1.20261204git%{shortcommit}%{?dist}
Summary:        A POSIX sh clone of the Nokia 6110 Snake game

License:        Unlicense
URL:            https://github.com/aaronNGi/%{name}
Source0:        %{url}/archive/%{commit}.tar.gz

BuildArch:      noarch

%description
%{name} is designed for POSIX-compatible shells and ANSI/VT-compatible
terminals.

The game relies on widely supported terminal escape sequences for cursor
movement and screen updates. These sequences are not specified by POSIX,
but are implemented by virtually all modern terminals.

%prep
%autosetup -n %{name}-%{commit}

%build

%install
install -Dpm 0755 %{name}.sh %{buildroot}%{_bindir}/%{name}

%files
%{_bindir}/%{name}
%license LICENSE
%doc README.md

%changelog
* Fri Dec 04 2026 Oğuz Ersen <oguz@ersen.moe> - 0-1.20261204git47bd017
- Initial version of the package
