#!/bin/sh
# On the server: deploy.sh staging|prod <git sha>. The site is static, so there is no data to back up;
# to roll back, promote an earlier commit.
set -eu
stage=$1
sha=$2
root=/opt/course-factory
case $stage in
  staging) name=course-factory-staging robots='noindex, nofollow' rule='Disallow: /' ;;
  prod) name=course-factory robots=all rule='Allow: /' ;;
  *) echo "usage: deploy.sh staging|prod <sha>" >&2; exit 2 ;;
esac
env_file="$root/$stage.env"
export APP_NAME="$name" TAG="$sha" ROBOTS_TAG="$robots" ROBOTS_RULE="$rule"
compose="docker compose --env-file $env_file -p $name -f $root/releases/$sha/deploy/compose.yml"

if [ "$stage" = staging ]; then
  docker build -t "course-factory:$sha" "$root/releases/$sha"
else
  # only a build that passed the staging check
  [ -f "$root/releases/$sha/.staging-ok" ] || { echo "$sha has not passed the staging check" >&2; exit 1; }
  docker image inspect "course-factory:$sha" >/dev/null
fi
$compose up -d --wait

# Traefik can miss a recreated container and answer 404.
host=$(sed -n 's/^APP_HOST=//p' "$env_file")
proxy=$(sed -n 's/^TRAEFIK_CONTAINER=//p' "$env_file")
route() {
  for _ in 1 2 3 4 5; do
    sleep 3
    code=$(curl -s -o /dev/null -w '%{http_code}' -H "Host: $host" http://127.0.0.1/ || true)
    [ "$code" != 404 ] && return 0
  done
  return 1
}
if ! route; then
  [ -n "$proxy" ] || { echo "no route for $host" >&2; exit 1; }
  echo "no route for $host; restarting the proxy once" >&2
  docker restart "$proxy" >/dev/null
  route
fi
