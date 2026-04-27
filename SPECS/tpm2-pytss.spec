Name:           tpm2-pytss
Version:        2.3.0
Release:        1%{?dist}
Summary:        Python wrapper for TSS (TPM2 Software Stack)
Summary(ru):    Python-оболочка для TSS (TPM2 Software Stack)

# RU: Upstream использует BSD-2-Clause; License приведён к точному SPDX-идентификатору.
# EN: Upstream uses BSD-2-Clause; License is set to an exact SPDX identifier.
License:        BSD-2-Clause
URL:            https://github.com/tpm2-software/tpm2-pytss
Source0:        https://github.com/tpm2-software/tpm2-pytss/archive/refs/tags/%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  git
BuildRequires:  python3-asn1crypto
BuildRequires:  python3-cffi
BuildRequires:  python3-devel
BuildRequires:  python3-packaging
BuildRequires:  python3-pip
BuildRequires:  python3-pkgconfig
BuildRequires:  python3-pycparser
BuildRequires:  python3-setuptools
BuildRequires:  python3-setuptools_scm
BuildRequires:  python3-wheel
BuildRequires:  tpm2-tss-devel

Requires:       python3
Requires:       python3-asn1crypto
Requires:       python3-cffi
Requires:       tpm2-tss

%description
tpm2-pytss provides Python bindings for the TPM2 Software Stack (TSS), enabling
applications to use TPM 2.0 functionality via Python.

%description -l ru
tpm2-pytss предоставляет Python-привязки к TPM2 Software Stack (TSS), позволяя
приложениям использовать функциональность TPM 2.0 из Python.

%prep
%autosetup -S git -p1 -n %{name}-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

%check
export PYTHONPATH=%{buildroot}%{python3_sitelib}
%pytest

%files
%{python3_sitelib}/*

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 2.3.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
