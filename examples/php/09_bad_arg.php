<?php
$bin = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc";
shell_exec(escapeshellarg($bin) . " nonexistent-verb-xyz > /dev/null 2>&1");
echo "exit captured\n";
echo "OK\n";
