#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
platform="${1:?android or ios}"
case "$platform" in android|ios) ;; *) exit 2;; esac
mkdir -p mobile/build/www
cp index.html manifest.webmanifest sw.js icon-192.png icon-512.png mobile/build/www/
cmp index.html mobile/build/www/index.html
cd mobile/build
cat > package.json <<'JSON'
{"name":"youssef-math-compass","version":"1.0.0","private":true}
JSON
npm install --save-exact "@capacitor/core@7" "@capacitor/cli@7" "@capacitor/$platform@7" "@capacitor-community/text-to-speech@6.1.0"
cat > capacitor.config.json <<'JSON'
{"appId":"com.hameedmath.youssefnabeel","appName":"بوصلة الحساب","webDir":"www","ios":{"contentInset":"automatic"},"android":{"allowMixedContent":false}}
JSON
python3 -m venv .iconenv
.iconenv/bin/pip install Pillow==11.3.0
