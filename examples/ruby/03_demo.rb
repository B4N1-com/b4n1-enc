# frozen_string_literal: true
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc"
out = `#{BIN} demo 2>&1`.strip
puts "demo: #{out[0, 120]}"
puts "OK"
