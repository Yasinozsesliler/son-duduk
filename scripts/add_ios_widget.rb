# CI'da arşivden önce çalışır: iOS ana ekran widget'ı hedefini projeye ekler (zaten varsa dokunmaz).
require 'xcodeproj'
p = Xcodeproj::Project.open('ios/App/App.xcodeproj')
if p.targets.any? { |t| t.name == 'RefmaniaWidget' }
  puts 'widget target already present'; exit 0
end
app = p.targets.find { |t| t.name == 'App' }
w = p.new_target(:app_extension, 'RefmaniaWidget', :ios, '17.0', nil, :swift)
grp = p.main_group.new_group('RefmaniaWidget', 'RefmaniaWidget')
src = grp.new_reference('RefmaniaWidget.swift')
grp.new_reference('Info.plist')
w.add_file_references([src])
w.build_configurations.each do |c|
  s = c.build_settings
  s['PRODUCT_BUNDLE_IDENTIFIER'] = 'com.sonduduk.hakem.RefmaniaWidget'
  s['INFOPLIST_FILE'] = 'RefmaniaWidget/Info.plist'
  s['GENERATE_INFOPLIST_FILE'] = 'NO'
  s['SWIFT_VERSION'] = '5.0'
  s['TARGETED_DEVICE_FAMILY'] = '1,2'
  s['SKIP_INSTALL'] = 'YES'
  s['CODE_SIGN_STYLE'] = 'Automatic'
  s['PRODUCT_NAME'] = '$(TARGET_NAME)'
  s['IPHONEOS_DEPLOYMENT_TARGET'] = '17.0'
  s['LD_RUNPATH_SEARCH_PATHS'] = '$(inherited) @executable_path/Frameworks @executable_path/../../Frameworks'
  s['APPLICATION_EXTENSION_API_ONLY'] = 'YES'
end
app.add_dependency(w)
ph = app.new_copy_files_build_phase('Embed Foundation Extensions')
ph.dst_subfolder_spec = '13'
bf = ph.add_file_reference(w.product_reference, true)
bf.settings = { 'ATTRIBUTES' => ['RemoveHeadersOnCopy'] }
p.save
puts 'widget target added'
