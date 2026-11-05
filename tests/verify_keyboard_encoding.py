"""Execute NORMKEY against a BIOS keyboard buffer in both Thai encodings."""
exec((__import__('pathlib').Path(__file__).parent/'verify_vga.py').read_text().split('\nm=Machine()')[0])
q=Machine();q.u.mem_write(0x1e000,b'\xcf')
q.u.mem_write(0x10000+symbols['OLDINT9'],bytes.fromhex('00 E0 00 10'))
def key(ch,encoding=0,layout=1,active=True,space_a0=0,scan=0x10,keypad=0):
 for name,value in (('DISPXLAT',encoding),('THAIMODE',layout),('CURRENT_MODE',4 if active else 0),('SPACE_A0',space_a0),('PANEL_5',keypad)):
  q.u.mem_write(0x10000+symbols[name],bytes([value]))
 q.u.mem_write(0x41a,bytes.fromhex('1E 00 20 00'))
 q.u.mem_write(0x41e,bytes([ch,scan]))
 q.call('NORMKEY',ds=0x40)
 assert q.u.mem_read(0x41a,4)==bytes.fromhex('1E 00 20 00')
 return int.from_bytes(q.u.mem_read(0x41e,2),'little')
# Known differing codes catch accidental reuse of the display conversion table.
for ch,tis,ku in (('k',0xd2,0xce),('j',0xe8,0xe0),('h',0xe9,0xe1),('f',0xb4,0xb2),('a',0xbf,0xbd)):
 for encoding,expected in ((0,tis),(1,ku),(0,tis),(1,ku)):
  actual=key(ord(ch),encoding)
  assert actual==expected,(ch,encoding,hex(actual),hex(expected))
  q.call('TRANSLATE_ALREADY_LOADED',ax=actual)
  assert q.u.reg_read(UC_X86_REG_AL)==tis,(ch,encoding,'display roundtrip')
print('PASS: changing TIS/Kaset back and forth changes BIOS key bytes immediately')
forward=bytes(q.u.mem_read(0x10000+symbols['XLAT_TBL'],256))
inverse=bytes(q.u.mem_read(0x10000+symbols['XLAT_TBL']+256,256))
for layout,table in ((1,'L524CH'),(2,'L0414H')):
 keys=bytes(q.u.mem_read(0x10000+symbols[table],96))
 for ch in range(0x21,0x80):
  raw=keys[ch-32]
  for encoding in (0,1):
   expected=raw
   if encoding and raw>=128:expected=inverse[raw] or 0xff
   if raw<128:expected|=0x1000
   assert key(ch,encoding,layout)==expected,(layout,ch,encoding)
   if raw>=128 and inverse[raw]:assert forward[inverse[raw]]==raw,(layout,ch)
print('PASS: both keyboard layouts, every printable key, ASCII scan codes and representable Kaset round trips')
for encoding in (0,1):
 assert key(ord('k'),encoding,active=False)==0x106b
 assert key(ord('k'),encoding,layout=0)==0x106b
 for ch in (8,9,13,27,32):assert key(ch,encoding)==(0x1000|ch)
 assert key(32,encoding,space_a0=1)==0x10a0
 # Numeric-keypad frame/currency tables retain their existing conversion path.
 for mode in (1,2,3):
  raw=q.u.mem_read(0x10000+symbols['L522BH']+12*(mode-1),1)[0]
  expected=forward[raw] if encoding else raw
  assert key(ord('7'),encoding,scan=0x47,keypad=mode)==expected
print('PASS: English/disabled/control/space keys and numeric-keypad modes retain their behaviour')
# Match the original VTHAI 2.42 fallback when TIS E5 has no Kaset code.
assert inverse[0xe5]==0
for encoding,expected in ((0,0xe5),(1,0xff),(0,0xe5),(1,0xff)):
 assert key(ord('|'),encoding)==expected
print('PASS: lak khang yao uses E5 in TIS and FF in Kaset, matching VTHAI 2.42')
