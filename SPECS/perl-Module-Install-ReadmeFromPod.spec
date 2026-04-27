Name:           perl-Module-Install-ReadmeFromPod
Version:        0.30
Release:        1%{?dist}
Summary:        Module::Install extension to convert POD to a README
Summary(ru):    Конвертация POD в README для Module::Install
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Module-Install-ReadmeFromPod
Source0:        https://cpan.metacpan.org/authors/id/B/BI/BINGOS/Module-Install-ReadmeFromPod-%{version}.tar.gz
# RU: Перегенерация README в UTF-8.
# EN: Regenerate README in UTF-8.
Patch0:         https://src.fedoraproject.org/rpms/perl-Module-Install-ReadmeFromPod/raw/rawhide/f/Module-Install-ReadmeFromPod-0.26-Regenerate-README-in-UTF-8.patch
# RU: Удаляем нестабильный тест для PDF.
# EN: Drop an unstable PDF newline test.
Patch1:         https://src.fedoraproject.org/rpms/perl-Module-Install-ReadmeFromPod/raw/rawhide/f/Module-Install-ReadmeFromPod-0.30-Do-not-test-PDF-file-for-new-lines.patch
# RU: Убираем лишнюю dev-зависимость в тестах.
# EN: Remove an unnecessary dev dependency in tests.
Patch2:         https://src.fedoraproject.org/rpms/perl-Module-Install-ReadmeFromPod/raw/rawhide/f/Module-Install-ReadmeFromPod-0.30-Test-InDistDir.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Убираем недоопределённые зависимости от генераторов.
# EN: Filter out under-specified generator dependencies.
%global         __requires_exclude %{?__requires_exclude:%{__requires_exclude}|}^perl\\(Module::Install::Base\\)$

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Config)
BuildRequires:  perl(inc::Module::Install)

BuildRequires:  perl(Module::Install::AutoLicense)
BuildRequires:  perl(Module::Install::AuthorRequires) >= 0.02
BuildRequires:  perl(Module::Install::GithubMeta)
BuildRequires:  perl(Module::Install::Metadata)

BuildRequires:  perl(base)
BuildRequires:  perl(Capture::Tiny) >= 0.05
BuildRequires:  perl(IO::All)
BuildRequires:  perl(Module::Install::Base) >= 1
BuildRequires:  perl(Pod::Html)
BuildRequires:  perl(Pod::Man)
BuildRequires:  perl(Pod::Markdown) >= 2
BuildRequires:  perl(Pod::Text) >= 3.13

Requires:       perl(Capture::Tiny) >= 0.05
Requires:       perl(IO::All)
Requires:       perl(Module::Install::Base) >= 1
Requires:       perl(Pod::Html)
Requires:       perl(Pod::Man)
Requires:       perl(Pod::Markdown) >= 2
Requires:       perl(Pod::Text) >= 3.13

%{?perl_default_filter}

%description
Module::Install::ReadmeFromPod is a Module::Install extension that generates a README file automatically from a file containing POD when the author runs Makefile.PL. Several output formats are supported, including plain text, HTML, PDF, or a manual page.

%description -l ru
Module::Install::ReadmeFromPod — расширение для Module::Install, которое автоматически генерирует файл README из POD при запуске Makefile.PL. Поддерживаются разные форматы вывода, включая plain text, HTML, PDF и man-страницы.

%prep
%autosetup -n Module-Install-ReadmeFromPod-%{version} -p1

# RU: Удаляем бандл inc/ — используем системную версию Module::Install.
# EN: Remove bundled inc/ — use system Module::Install.
rm -rf inc
perl -i -ne 'print $_ unless m{^inc/}' MANIFEST

# RU: Документация не должна быть исполняемой.
# EN: Documentation must not be executable.
chmod -x tools/git-log.pl

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%files -f %{name}.files
%license LICENSE
%doc Changes README tools

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.30-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
