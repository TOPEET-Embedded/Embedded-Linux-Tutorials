#!/bin/sh
# Local host-only prerequisite check. No board or network access.
set -eu
for cmd in cc make ssh; do
    if command -v "$cmd" >/dev/null 2>&1; then
        printf '%s: available\n' "$cmd"
    else
        printf '%s: missing\n' "$cmd"
    fi
done
compiler=${CC:-cc}
if ! command -v "$compiler" >/dev/null 2>&1; then
    printf '%s\n' "Compiler not found: $compiler" >&2
    exit 2
fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
cat > "$work/preflight.c" <<'C'
#include <stdint.h>
#include <stdio.h>
int main(void) {
    uint32_t value = 0;
    const uint32_t mask = UINT32_C(1) << 3;
    value |= mask;
    if (value != UINT32_C(8)) return 1;
    value &= ~mask;
    if (value != 0) return 1;
    puts("Host C bit-mask check: PASS");
    return 0;
}
C
"$compiler" -std=c99 -Wall -Wextra -Werror "$work/preflight.c" -o "$work/preflight"
result=$("$work/preflight")
[ "$result" = 'Host C bit-mask check: PASS' ] || exit 3
printf '%s\n' "$result"
