SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.ONESHELL:

package_dir := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/..)
outdir ?= $(CURDIR)

.PHONY: srpm
srpm:
	@spec_file="$(or $(strip $(spec)),$(package_dir)/kontainer.spec)"
	if [[ -d "$$spec_file" ]]; then spec_file="$$spec_file/kontainer.spec"; fi
	spec_file=$$(realpath -e -- "$$spec_file")
	mkdir -p -- "$(outdir)"
	output=$$(realpath -- "$(outdir)")

	for tool in rpmbuild rpmspec curl sha256sum; do
	    if ! command -v "$$tool" >/dev/null; then
	        dnf -y install rpm-build /usr/bin/curl /usr/bin/sha256sum
	        break
	    fi
	done

	work=$$(mktemp -d)
	trap 'rm -rf -- "$$work"' EXIT
	cd "$$work"
	source_url=$$(rpmspec -P "$$spec_file" | awk '$$1 == "Source0:" {print $$2}')
	archive=$${source_url##*#/}
	[[ "$$archive" == Kontainer-*.tar.gz && "$$archive" != */* ]]
	curl -fsSL --proto '=https' --retry 4 --connect-timeout 30 \
	    -o "$$archive" "$${source_url%%#*}"
	sha256sum --strict -c "$(package_dir)/.copr/sources.sha256"
	rpmbuild -bs --define "_topdir $$work" --define "_sourcedir $$work" \
	    --define "_srcrpmdir $$output" "$$spec_file"
