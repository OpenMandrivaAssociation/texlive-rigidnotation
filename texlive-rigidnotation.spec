%global tl_name rigidnotation
%global tl_revision 71264

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.0
Release:	%{tl_revision}.1
Summary:	Typeset vectors and matrices following the RIGID notation
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/rigidnotation
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/rigidnotation.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/rigidnotation.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/rigidnotation.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(l3packages)
Requires:	texlive(mathtools)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides LaTeX macros to easily and concisely typeset
vectors and matrices in a flexible way such as to follow the RIGID
notation convention. The package enables the user to define custom
commands that can then be used in any math-mode environment to
efficiently and rigorously typeset the notational elements commonly used
in robotics research (and many other fields) for position vectors,
rotation matrices, pose matrices, etc.

