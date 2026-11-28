#!/usr/bin/env bash
# Generic helper to commit local changes and push to GitHub.
#
# Source it (recommended — keeps you in the same shell):
#   source ./push-to-github.sh
#   source ./push-to-github.sh "your commit message"
#
# Or run it:
#   ./push-to-github.sh "your commit message"
#
# Optional environment variables (generic — any account/org):
#   GITHUB_REPO_URL   e.g. https://github.com/ORG/REPO.git  or  git@github.com:ORG/REPO.git
#   GIT_BRANCH        default: current branch, or main if none
#   GIT_REMOTE        default: origin
#   COMMIT_MESSAGE    used when no message argument is passed

# Do not use `set -e` when sourced — it would kill the parent shell.
_PUSH_GITHUB_SOURCED=0
if [[ "${BASH_SOURCE[0]}" != "${0}" ]]; then
  _PUSH_GITHUB_SOURCED=1
fi

_push_github_fail() {
  echo "Error: $*" >&2
  if [[ $_PUSH_GITHUB_SOURCED -eq 1 ]]; then
    return 1
  fi
  exit 1
}

_push_to_github() {
  local root msg remote branch url

  root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  cd "$root" || return 1

  msg="${1:-${COMMIT_MESSAGE:-}}"
  remote="${GIT_REMOTE:-origin}"

  if ! command -v git >/dev/null 2>&1; then
    _push_github_fail "git is not installed"
    return 1
  fi

  if [[ ! -d .git ]]; then
    echo "No git repo here — initializing..."
    git init || { _push_github_fail "git init failed"; return 1; }
  fi

  branch="${GIT_BRANCH:-$(git rev-parse --abbrev-ref HEAD 2>/dev/null || true)}"
  if [[ -z "$branch" || "$branch" == "HEAD" ]]; then
    branch="main"
    git checkout -B "$branch" 2>/dev/null || git branch -M "$branch"
  fi

  echo "Staging all changes..."
  git add -A

  if git diff --cached --quiet; then
    echo "Nothing new to commit."
  else
    if [[ -z "$msg" ]]; then
      if [[ -t 0 ]]; then
        printf "Commit message: "
        read -r msg
      fi
      msg="${msg:-Update project files}"
    fi
    git commit -m "$msg" || { _push_github_fail "commit failed"; return 1; }
    echo "Committed: $msg"
  fi

  if ! git remote get-url "$remote" >/dev/null 2>&1; then
    url="${GITHUB_REPO_URL:-}"
    if [[ -z "$url" ]]; then
      if [[ -t 0 ]]; then
        printf "GitHub repo URL (HTTPS or SSH): "
        read -r url
      fi
    fi
    if [[ -z "$url" ]]; then
      _push_github_fail "No remote configured. Set GITHUB_REPO_URL or pass a remote URL when prompted."
      return 1
    fi
    case "$url" in
      ttps://*) url="h${url}" ;;
      tps://*) url="ht${url}" ;;
    esac
    git remote add "$remote" "$url" || { _push_github_fail "failed to add remote"; return 1; }
    echo "Added remote '$remote' -> $url"
  else
    url="$(git remote get-url "$remote")"
    case "$url" in
      ttps://*) url="h${url}" ;;
      tps://*) url="ht${url}" ;;
    esac
    if [[ "$url" != "$(git remote get-url "$remote")" ]]; then
      git remote set-url "$remote" "$url" || { _push_github_fail "failed to fix remote URL"; return 1; }
    fi
    echo "Using remote '$remote' -> $url"
  fi

  echo "Pushing branch '$branch' to '$remote'..."
  if ! git push -u "$remote" "$branch"; then
    _push_github_fail "push failed (check auth: gh auth login, SSH key, or HTTPS token)"
    return 1
  fi

  echo "Done. Branch '$branch' is on GitHub."
  return 0
}

_push_to_github "$@"
_PUSH_GITHUB_STATUS=$?

# Clean up helper names when sourced so the shell stays tidy
if [[ $_PUSH_GITHUB_SOURCED -eq 1 ]]; then
  unset -f _push_to_github _push_github_fail 2>/dev/null || true
  unset _PUSH_GITHUB_SOURCED
  return $_PUSH_GITHUB_STATUS
fi
exit $_PUSH_GITHUB_STATUS
