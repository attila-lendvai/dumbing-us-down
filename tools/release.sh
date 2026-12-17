#!/usr/bin/env bash
# Sign today's (or TAG's) release tag with the local PGP key and push it to
# the public remote, starting the GitHub release workflow.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

TAG="${TAG:-$(TZ=Europe/Budapest date +%F)}"
REMOTE="${REMOTE:-origin}"
MAIN_BRANCH="${MAIN_BRANCH:-main}"
SIGNING_KEY="${SIGNING_KEY:-}"

die() {
    echo "release: $*" >&2
    exit 1
}

parsed="$(date -d "$TAG" +%F 2>/dev/null || true)"
[ "$parsed" = "$TAG" ] || die "TAG '$TAG' is not a valid YYYY-MM-DD date"

if [ -n "$(git status --porcelain)" ]; then
    die "working tree is not clean; commit or stash changes first"
fi

command -v gpg >/dev/null 2>&1 || die "gpg not found"
if ! gpg --list-secret-keys --with-colons 2>/dev/null |
        awk -F: '$1 == "sec" { found = 1 } END { exit !found }'; then
    die "no PGP secret key available in the default keyring"
fi

git remote get-url "$REMOTE" >/dev/null 2>&1 ||
    die "remote '$REMOTE' not configured (set REMOTE=...)"

# Make sure the tagged commit is on the remote main branch. Only fast-forward
# main; never force it (the tag itself is replaceable by design).
git fetch "$REMOTE"
remote_main="refs/remotes/$REMOTE/$MAIN_BRANCH"
if git rev-parse --verify --quiet "$remote_main" >/dev/null; then
    if [ "$(git rev-parse HEAD)" = "$(git rev-parse "$remote_main")" ]; then
        :
    elif git merge-base --is-ancestor "$remote_main" HEAD; then
        echo "pushing release commit to $REMOTE/$MAIN_BRANCH"
        git push "$REMOTE" "HEAD:refs/heads/$MAIN_BRANCH"
    else
        die "HEAD does not fast-forward $REMOTE/$MAIN_BRANCH; " \
            "pull/merge the remote changes first"
    fi
else
    echo "pushing release commit to $REMOTE/$MAIN_BRANCH"
    git push "$REMOTE" "HEAD:refs/heads/$MAIN_BRANCH"
fi

tag_args=(tag -f -s)
if [ -n "$SIGNING_KEY" ]; then
    tag_args+=(-u "$SIGNING_KEY")
fi
git "${tag_args[@]}" "$TAG" -m "$TAG"
git verify-tag "$TAG" >/dev/null ||
    die "could not verify the signed tag with the local public keyring"

# Reusing a date replaces that day's release (the workflow supports it).
git push --force "$REMOTE" "refs/tags/$TAG"

echo "signed tag $TAG pushed to $REMOTE; the GitHub release workflow is now building it."
echo "public key for tag verification: https://lendvai.name/attila.lendvai.aexpk"
