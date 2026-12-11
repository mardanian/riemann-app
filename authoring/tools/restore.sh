#!/bin/sh
G=$(dirname "$0")/..; A=$G/a.sh; F=/data/data/com.usafshah.riemann/files/calculator.json
$A shell am force-stop com.usafshah.riemann
$A push $G/backup-orig/calculator.json /data/local/tmp/calc.json >/dev/null
$A shell su 0 cp /data/local/tmp/calc.json $F
$A shell su 0 chown u0_a220:u0_a220 $F
$A shell su 0 chmod 600 $F
$A shell rm /data/local/tmp/calc.json
$A shell su 0 cat $F | cmp - $G/backup-orig/calculator.json && echo RESTORED-IDENTICAL
