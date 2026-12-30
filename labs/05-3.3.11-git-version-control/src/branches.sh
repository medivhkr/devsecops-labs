#!/usr/bin/env bash
set -euo pipefail

mkdir -p ~/labs/devnet-src/git-intro
cd ~/labs/devnet-src/git-intro
git config --global user.name "Adis Azamatov"
git config --global user.email 147084862+medivhkr@users.noreply.github.com
git init

echo "I am on my way to passing the Cisco DEVASC exam" > DEVASC.txt
git add DEVASC.txt
git commit -m "Committing DEVASC.txt to begin tracking changes"
echo "I am beginning to understand Git!" >> DEVASC.txt
git commit -a -m "Added additional line to file"
echo "This text was added originally while in the feature branch" >> DEVASC.txt
git commit -a -m "Added a third line in feature branch"

git checkout -b test
sed -i 's/Cisco/NetAcad/' DEVASC.txt
git commit -a -m "Change Cisco to NetAcad"
git checkout master
sed -i 's/Cisco/DevNet/' DEVASC.txt
git commit -a -m "Changed Cisco to DevNet"
