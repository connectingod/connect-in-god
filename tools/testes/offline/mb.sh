#!/bin/bash
export http_proxy=http://127.0.0.1:8444 https_proxy=http://127.0.0.1:8444 no_proxy=localhost,127.0.0.1
exec /usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser "$@"
