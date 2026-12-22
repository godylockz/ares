#!/bin/sh
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
sigma_dir="$script_dir/vendor/sigmapotato"
sigma_url=https://github.com/mverschu/SigmaPotato.git
sigma_commit=018177049ce436b05f51945b97cdb34752233b69

if [ ! -d "$sigma_dir/.git" ]; then
    mkdir -p "$script_dir/vendor"
    git clone --quiet --filter=blob:none "$sigma_url" "$sigma_dir"
fi
if [ "$(git -C "$sigma_dir" remote get-url origin)" != "$sigma_url" ]; then
    echo "Unexpected SigmaPotato origin in $sigma_dir" >&2
    exit 1
fi
if ! git -C "$sigma_dir" cat-file -e "$sigma_commit^{commit}" 2>/dev/null; then
    git -C "$sigma_dir" fetch --quiet origin "$sigma_commit"
fi
git -C "$sigma_dir" checkout --quiet --detach "$sigma_commit"

dotnet build "$script_dir/AresRelay.csproj" -c Release --nologo -v quiet
dotnet build "$script_dir/AresSystemRelay.csproj" -c Release --nologo -v quiet
cp "$script_dir/bin/Release/net48/ares_relay.exe" "$script_dir/ares_relay.exe"
cp "$script_dir/bin/Release/net48/ares_system_relay.exe" "$script_dir/ares_system_relay.exe"
sha256sum "$script_dir/ares_relay.exe" "$script_dir/ares_system_relay.exe"
