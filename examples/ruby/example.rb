# b4n1-enc: ask the engine its version and run the offline demo. No network.
require "b4n1enc"

client = B4n1Enc::Client.new
version = client.version.to_s.strip
raise "the engine did not report a version" if version.empty?
demo = client.demo.to_s.strip
raise "the offline demo returned nothing" if demo.empty?

puts "b4n1-enc SDK #{B4n1Enc::SDK_VERSION} engine #{version.split.last}"
