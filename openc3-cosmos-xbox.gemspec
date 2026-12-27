# encoding: ascii-8bit

# Copyright 2026, OpenC3, Inc.
# All Rights Reserved.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See LICENSE.md for more details.

Gem::Specification.new do |s|
  s.name = 'openc3-cosmos-xbox'
  s.summary = 'OpenC3 openc3-cosmos-xbox plugin'
  s.description = <<-EOF
    Adds a target and interface to an Xbox Wireless Controller to COSMOS through a bridge
  EOF
  s.licenses = ['MIT']
  s.authors = ['OpenC3, Inc.']
  s.email = ['plugins@openc3.com']
  s.homepage = 'https://github.com/OpenC3/openc3-cosmos-xbox'
  s.platform = Gem::Platform::RUBY

  if ENV['VERSION']
    s.version = ENV['VERSION'].dup
  else
    time = Time.now.strftime("%Y%m%d%H%M%S")
    s.version = '0.0.0' + ".#{time}"
  end
  s.files = Dir.glob("{targets,lib,tools,microservices,public}/**/*") + %w(Rakefile README.md LICENSE.md plugin.txt requirements.txt)
  s.metadata = {
    "source_code_uri" => "https://github.com/OpenC3/openc3-cosmos-xbox",
    "openc3_store_title" => "Xbox Wireless Controller",
    "openc3_store_description" => "This plugin connects an Xbox Series X|S controller to COSMOS over Bluetooth. It reports every stick, trigger and button, controls the rumble motors, and implements the GAMEPAD ontology.",
    "openc3_store_keywords" => "xbox, xbox series x, xbox series s, controller, gamepad, hid, bluetooth, target",
    "openc3_store_image" => "public/store_img.png",
    "openc3_store_access_type" => "public",
    "openc3_cosmos_minimum_version" => "8.0.0",
    "openc3_discovery" => "openc3.discovery.hid_discovery 0x045E 0x0B13"
  }
end
