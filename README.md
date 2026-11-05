# GThai VGA

ไดรเวอร์ภาษาไทยสำหรับ DOS รุ่น **3.35** ใช้ VGA 640×480 สี 16 สี และฟอนต์ 8×19 จุด มีสองรุ่นจาก source เดียวกัน: รุ่น 8086 และรุ่น 386 ขึ้นไป

## ประวัติและเครดิต

**VTHAI เป็นผลงานของคุณวิชัย ปฏิภาภรณ์ (Wichai Patipaporn)**

Gary Butler นำโปรแกรม VTHAI มา disassemble แก้ไขให้รองรับเครื่องพิมพ์ IBM และพัฒนาต่อเป็น **GTHAI** ส่วนโครงการนี้พัฒนาต่อจาก GThai 3.12 เพื่อปรับการแสดงผลเป็น VGA Graphics Mode และแก้ไขข้อบกพร่องเพิ่มเติม

VTHAI/GTHAI รุ่นเดิมใช้ **EGA Graphics Mode 640×350** กับฟอนต์ **8×14 จุด** บนการ์ด EGA และ VGA และมีส่วนรองรับ Hercules แยกต่างหาก โครงการนี้เปลี่ยนการแสดงผลเป็น **VGA Graphics Mode 640×480** กับฟอนต์ **8×19 จุด** เพื่อเพิ่มรายละเอียดของตัวอักษร และตัดส่วนรองรับ Hercules และ EGA ออก

### ที่มาของฟอนต์

ฟอนต์ชุดปรับปรุงนำรูปอักษรจากหลายแหล่งมาประกอบและปรับแต่งให้เหมาะกับขนาด 8×19 จุด ได้แก่

- ระบบภาษาไทย **AxTHAI**
- ระบบภาษาไทย **ThaiPro**
- **AST ROM BIOS Font**

### การแก้ไขเพิ่มเติมจาก GTHAI เดิม

- แก้ไขการทำงานร่วมกับ **Microsoft EDIT** ให้แสดงหน้าจอได้ครบ
- แก้ไขการทำงานร่วมกับ **Norton Commander** ให้แสดงผลได้ถูกต้อง
- เพิ่มการตรวจ `░ ▒ ▓` แนวตั้ง และตรวจขอบแถว/จอเพื่อไม่ให้อ่านข้ามพื้นที่ข้อความ
- ปรับการตรวจเส้นกรอบโดยใช้สีของช่องข้างเคียงร่วมกับบริบทตัวอักษร

## English summary

**GThai VGA** is a DOS Thai display and printer driver updated for **VGA 640×480, 16 colours, and 8×19-pixel fonts**, with two executables built from the same source: **GTHAI.COM** for 8086-class CPUs and **GTHAI386.COM** for 386 or newer CPUs.

The original **VTHAI** was created by **Wichai Patipaporn**. **Gary Butler** disassembled VTHAI, added IBM printer support, and developed it into **GTHAI**. This project builds on GThai 3.12, updates its graphics display, and fixes additional compatibility issues.

The original EGA/VGA display path used **EGA graphics mode at 640×350 with 8×14-pixel fonts**, alongside a separate Hercules display path. This project switches to **VGA graphics mode at 640×480 with 8×19-pixel fonts** for more detailed glyphs and removes Hercules and EGA support.

The revised fonts combine and adapt glyphs from **AxTHAI**, **ThaiPro**, and **AST ROM BIOS Font**. Fixes improve display compatibility with **Microsoft EDIT** and **Norton Commander**. Frame and shading detection uses character context, checks screen boundaries, and considers neighbouring cell colours when identifying vertical lines.

Display options include English, Thai 8-line mode without automatic vowel/tone composition, and Thai 25-line mode with composition. The settings dialog supports the taller fonts, and the Thai cursor spans the full character height.

Both executables provide the same features and fonts; load only one at a time. GTHAI386.COM additionally uses 32-bit moves and ORs for glyph copying and vowel/tone composition, `REPE CMPSD` for the changed-screen check, and a single `SHR reg,4` in colour setup; the rest, including all VGA output, is identical. Version 3.35 fixes Thai keyboard output when Kasetsart encoding is selected, using TIS-to-Kasetsart conversion for input and the existing reverse direction for display. Version 3.34 updates the Thai font (`GTHAI2-19.FON`): bolder glyphs and a corrected mai taikhu position. Version 3.33 shrinks the resident driver by 867 bytes by sharing the dialog drawing code without changing its output. Version 3.32 fixes popup dialogs inheriting interrupted batch state and protects individual VGA glyph updates from interrupts. Version 3.31 reduces repeated VGA register setup during Thai 25-line screen updates in both builds, while the 386 build also compares text using `CMPSD`. The 386 build remains a 16-bit DOS real-mode program, uses 32-bit instructions for glyph copying and composition, and preserves the interrupted program’s upper register bits. VGA drawing and latch scrolling remain byte-based. In the version 3.30 DOSBox-X comparison on the same emulated 386, it reduced Thai composition time by **23.1%** and composed Thai drawing time by **9.2%**. These are emulator microbenchmarks, not real-hardware measurements; see the [benchmark report](docs/BENCHMARK.md).

## ความสามารถ

- แสดงข้อความ 80 คอลัมน์ × 25 แถว รองรับโหมดอังกฤษ ไทย 8 บรรทัด (ไม่ผสมสระ–วรรณยุกต์อัตโนมัติ) และไทย 25 บรรทัด
- ผสมพยัญชนะ สระ และวรรณยุกต์ โดยยกวรรณยุกต์เมื่อมีสระบน
- ตรวจเส้นกรอบและแรเงา ทั้งแนวนอนและแนวตั้ง ใช้สีช่องข้างเคียงช่วยตรวจเส้นตั้ง
- หน้าตั้งค่ารองรับฟอนต์ 8×19 จุด และ cursor ไทยสูงเต็มตัวอักษร
- รุ่น 3.35 แก้การพิมพ์ภาษาไทยเมื่อเลือกรหัสเกษตร โดยใช้ตารางแปลงขาเข้าคนละทิศกับการแสดงผล
- รุ่น 3.34 ปรับฟอนต์ไทย `GTHAI2-19.FON` ให้ตัวหนาขึ้นและแก้ตำแหน่งไม้ไต่คู้ (็)
- รุ่น 3.33 ลดขนาดโปรแกรมที่ค้างในหน่วยความจำลง 867 ไบต์โดยรวมโค้ดวาดกรอบและข้อความของเมนู ภาพที่แสดงเหมือนเดิมทุกไบต์
- รุ่น 3.32 ยกเลิกสถานะวาดเป็นชุดก่อนเปิดหน้าต่าง และกัน interrupt ระหว่างเขียนอักษรหนึ่งตัว เพื่อป้องกันข้อความปุ่มเสียเมื่อเปิดหน้าต่างแทรกการวาดจอ

ส่วนแสดงผลใช้ VGA mode 12h โดยไม่มี backend Hercules/EGA

## เปรียบเทียบภาพ EGA และ VGA

แสดง screenshot จากไฟล์ PNG ต้นฉบับโดยไม่ปรับขนาดหรือยืดสัดส่วน: EGA มีขนาด **640×350** และ VGA มีขนาด **640×480** จึงมีความสูงต่างกัน คลิกภาพเพื่อเปิดไฟล์ต้นฉบับได้

### Norton Commander

**VTHAI/GTHAI เดิม EGA — 640×350, ฟอนต์ 8×14 จุด**

<a href="docs/images/norton-commander-ega.png"><img src="docs/images/norton-commander-ega.png" alt="Norton Commander ในโหมด EGA 640x350 ฟอนต์ 8x14"></a>

**GTHAI VGA — 640×480, ฟอนต์ 8×19 จุด** (ภาพจาก GThai 3.33 ฟอนต์ไทยชุดใหม่)

<a href="docs/images/norton-commander-vga.png"><img src="docs/images/norton-commander-vga.png" alt="Norton Commander ในโหมด VGA 640x480 ฟอนต์ 8x19"></a>

### หน้าตั้งค่า

**VTHAI/GTHAI เดิม EGA — GThai 3.12, ฟอนต์ 8×14 จุด**

<a href="docs/images/settings-ega.png"><img src="docs/images/settings-ega.png" alt="หน้าตั้งค่า GThai 3.12 ในโหมด EGA"></a>

**GTHAI VGA — ฟอนต์ 8×19 จุด** (ภาพจาก GThai 3.33 ฟอนต์ไทยชุดใหม่)

<a href="docs/images/settings-vga.png"><img src="docs/images/settings-vga.png" alt="หน้าตั้งค่า GThai ในโหมด VGA 640x480 ฟอนต์ 8x19"></a>

## ใช้งานบน DOS

เลือกโปรแกรมให้ตรงกับ CPU แล้วนำไปไว้ในเครื่อง DOS หรือไดรฟ์ที่ mount ใน DOSBox-X:

| โปรแกรม | CPU | ส่วนผสมฟอนต์ |
|---|---|---|
| `output/GTHAI.COM` | 8086 ขึ้นไป | คำสั่ง 16-bit |
| `output/GTHAI386.COM` | 386 ขึ้นไป | ใช้ EAX คัดลอกและผสม glyph ครั้งละ 32-bit และเทียบจอครั้งละ 2 ช่อง |

ทั้งสองรุ่นมีความสามารถ ฟอนต์ และการตั้งค่าเหมือนกัน เลือก `GTHAI.COM` สำหรับ 8086/8088/186/286 หรือเลือก `GTHAI386.COM` สำหรับ 386 ขึ้นไปที่ต้องการส่วนผสมฟอนต์ที่เร็วขึ้น ทั้งสองรุ่นต้องใช้การ์ด VGA

ติดตั้งเพียงตัวเดียว โดยรุ่นปกติเรียก:

```dos
GTHAI
```

หรือสำหรับเครื่อง 386 ขึ้นไป:

```dos
GTHAI386
```

รุ่น 386 ยังคงทำงานใน DOS real mode แบบ 16-bit และตรวจ CPU ก่อนติดตั้ง การผสมฟอนต์ใช้คำสั่ง 32-bit โดยรักษาค่า register ส่วนบนของโปรแกรมเดิม ส่วนการเขียน VGA และการเลื่อนภาพด้วย latch ยังเป็นแบบไบต์ จึงไม่ใช่การเขียน VGA ครั้งละ 32-bit

- ปุ่ม `` ` ``: สลับแป้นพิมพ์ไทย/อังกฤษ
- Ctrl + backtick: เปิดหน้าตั้งค่า
- Alt + backtick: เปิดหน้าถอดไดรเวอร์
- `GTHAI U` หรือ `GTHAI386 U`: ถอดไดรเวอร์จากบรรทัดคำสั่ง เมื่อไม่มีโปรแกรมอื่น hook interrupt ต่ออยู่

หากมีไดรเวอร์รุ่นเก่าค้างอยู่ ให้ถอดรุ่นเก่าหรือเริ่ม DOS ใหม่ก่อนโหลดรุ่นนี้

## Build

ต้องมี PowerShell และ JWasm ที่รองรับ `INCBIN`:

```powershell
.\build.ps1 -Assembler C:\tools\jwasm.exe
```

ถ้า JWasm อยู่ใน PATH เรียก `./build.ps1` ได้เลย build ครั้งเดียวได้ `output/GTHAI.COM` และ `output/GTHAI386.COM` พร้อม listing แยกที่ `work/GTHAI.lst` และ `work/GTHAI386.lst`

รุ่นปกติใช้ `.8086` ส่วนรุ่น 386 กำหนด `CPU_386=1` ให้ assembler และใช้ `.386` โดยทั้งคู่กำหนด code segment เป็น `USE16` อย่างชัดเจน การ build จะประกอบทั้งสองตัวให้ผ่านก่อนแทนที่ไฟล์ใน `output/`

ฟอนต์ทั้งสองชุดเป็น bitmap ดิบ ไม่ใช่ฟอนต์ Windows:

| ไฟล์ | ขนาด |
|---|---:|
| `fonts/GTHAI1-19.FON` | 4,864 ไบต์ |
| `fonts/GTHAI2-19.FON` | 4,864 ไบต์ |

แต่ละชุดมี 256 ตัว × 19 ไบต์ แก้ฟอนต์แล้ว build ได้โดยตรง โค้ดใช้แมโคร `INCLUDEBIN` เรียก `INCBIN` ของ JWasm และใช้ตารางตำแหน่งร่วม 512 ไบต์ ไม่มี padding 13 ไบต์ต่อตัว

## ทดสอบ

ต้องมี Python และติดตั้ง dependency สำหรับทดสอบ:

```powershell
python -m pip install -r requirements-dev.txt
python tests/run_all.py
```

ให้ build ก่อนทดสอบ ตัวรันจะทดสอบทั้งสอง executable รวมถึงการรักษา register 32-bit และการตรวจ CPU ชุดทดสอบรันคำสั่งของ COM จริงในโหมด 16-bit ผ่าน Unicorn ร่วมกับแบบจำลองหน่วยความจำ VGA ตรวจฟอนต์ สี การผสมอักขระ cursor การเลื่อนจอ การสลับโหมด และขอบเขตการอ่านแรเงา

เคยตรวจการทำงานด้วย DOSBox-X รวมถึงหน้าตั้งค่า EDIT และการออกจาก VALET รวมถึงตรวจติดตั้งรุ่นปกติบน CPU 8086, รุ่น 386 บน CPU 386 และการปฏิเสธรุ่น 386 บน CPU 286 แต่ยังไม่มีผลวัดเวลาบนการ์ด VGA จริง

## การแสดงผล

- ใช้ VGA write mode 3 และคลี่คำสั่งวาดทั้ง 19 แถว
- ทั้งสองรุ่นเก็บสถานะ VGA ระหว่างวาดอักษรต่อเนื่องในโหมดไทย 25 บรรทัด ลด `OUT` จาก 7 เหลือ 4 ครั้งหลังตัวแรก และคืนสถานะก่อนวาดช่องว่าง/cursor และเมื่อจบการอัปเดต
- รุ่น 386 ใช้ `REPE CMPSD` ตรวจข้อความครั้งละสองช่อง และตรวจซ้ำระดับ WORD เพื่อหาช่องแรกที่ต่างอย่างแม่นยำ
- วาดใหม่เฉพาะข้อมูลข้อความที่เปลี่ยน
- ย้ายพื้นที่ภาพเริ่มที่ offset E000h และวนผ่านขอบ 64 KB เพื่อเว้นพื้นที่ B800 สำหรับข้อความและสำรองจอ
- ใช้การคัดลอกแบบไบต์ในการเลื่อนภาพด้วย VGA latch

การตรวจกรอบใช้กฎจากบริบท จึงอาจตีความตัวอักษรไทยที่เรียงซ้ำและมีสีข้างเคียงเข้าเกณฑ์เป็นเส้นกรอบได้ พื้นที่แสดงผลข้อความรองรับ page 0

## ไฟล์ในโครงการ

| ตำแหน่ง | เนื้อหา |
|---|---|
| `GTHAI.ASM`, `GTHAI.INC` | source ไดรเวอร์ |
| `fonts/` | ฟอนต์ที่ฝังในโปรแกรม |
| `output/GTHAI.COM` | โปรแกรม DOS สำหรับ 8086 ขึ้นไป |
| `output/GTHAI386.COM` | โปรแกรม DOS สำหรับ 386 ขึ้นไป |
| `tests/` | ชุดทดสอบทั้ง GTHAI และ GTHAI386 |
| `tools/benchmark_dosbox.py` | เครื่องมือเทียบความเร็วทั้งสองรุ่นบน DOSBox-X |
| `docs/BENCHMARK.md` | วิธีวัดเวลา ผลทดสอบ และข้อจำกัด |
| `docs/benchmarks/` | ผลวัดดิบสำหรับตรวจสอบ |
| `docs/images/` | ภาพเปรียบเทียบ EGA และ VGA |
| `CHANGES.md` | สรุปการปรับปรุง |
| `API.md` | คำสั่ง INT 10h ของไดรเวอร์ พารามิเตอร์ และข้อจำกัดจาก source |

เครดิตในโปรแกรม: `Customization by Gary Butler, VGA mode by too101`


## ความแตกต่างด้านประสิทธิภาพของรุ่น 386

`GTHAI386.COM` สร้างจาก source เดียวกับ `GTHAI.COM` แต่เลือกคำสั่ง 386 ในจุดที่ช่วยได้จริง มี 4 จุด:

- **คัดลอก glyph (`COPY_GLYPH19`)** ใช้ EAX คัดลอกครั้งละ 4 แถว ส่วนรุ่นปกติคัดลอกครั้งละ 2 แถวด้วย AX
- **ผสมสระและวรรณยุกต์ (`OR_GLYPH_ROWS`)** ใช้ `OR` แบบ DWORD ครั้งละ 4 แถว
- **ตรวจว่าจอเปลี่ยนหรือไม่ (`COMPARE_TEXT386`)** ใช้ `REPE CMPSD` เทียบข้อความครั้งละ 2 ช่อง แล้วถอยมาเทียบระดับ WORD เพื่อหาช่องแรกที่ต่างอย่างแม่นยำ รุ่นปกติใช้ `REPZ CMPSW`
- **เตรียมสีพื้นหลัง** ใช้ `SHR reg,4` คำสั่งเดียวแทนการเลื่อนบิตทีละ 1 ตำแหน่ง 4 ครั้ง (`VGA_GLYPH_SETUP`, `L6289H`)

รุ่น 386 รักษาค่า EAX ส่วนบนด้วย `PUSH EAX`/`POP EAX` เพราะโปรแกรมที่เรียกผ่าน interrupt อาจใช้ค่านั้น ยังทำงานใน DOS real mode แบบ 16-bit และตรวจ CPU ก่อนติดตั้ง ส่วนที่ไม่ต่างกัน ได้แก่ การเขียน VGA ด้วย write mode 3 การเลื่อนจอ การส่งข้อมูลไปพอร์ต VGA และขนาดโปรแกรม (ต่างกันเพียงไม่กี่สิบไบต์) รุ่นปกติยังใช้คำสั่ง 8086 ทั้งหมด

| รูทีน | GTHAI | GTHAI386 |
|---|---:|---:|
| คัดลอก glyph 19 แถว | 23 คำสั่ง | 17 คำสั่ง |
| OR glyph 19 แถว | 24 คำสั่ง | 18 คำสั่ง |
| OR วรรณยุกต์ที่ยกขึ้น 3 แถว | 20 คำสั่ง | 14 คำสั่ง |

ตัวเลขมาจาก trace รูทีนใน COM รวมการคืน register แต่ไม่ใช่ผลวัดเวลา ความเร็วจริงขึ้นกับ CPU และบัสของเครื่อง รุ่น 3.31 เพิ่มการใช้สถานะ VGA ร่วมระหว่างวาดในทั้งสอง executable และใช้ CMPSD ตรวจจอเฉพาะรุ่น 386

ผลวัดรุ่น 3.30 ด้วย DOSBox-X บน CPU จำลอง 386 และค่า cycles เท่ากัน: รุ่น 386 ใช้เวลาผสมฟอนต์ลดลง 23.1% วาดข้อความไทยลดลง 9.2% และวาดอังกฤษลดลง 2.5% ดู [วิธีทดสอบและผลละเอียด](docs/BENCHMARK.md) ตัวเลขนี้เป็นผลในตัวจำลอง ยังไม่ได้วัดบนเครื่องจริง

ผลวัดสถานการณ์ใช้งานจริงของรุ่น 3.32 ใน DOSBox-X (profile `scenarios`) รุ่น 386 เทียบกับรุ่นปกติ: แก้ตัวอักษรหนึ่งช่องแล้วอัปเดตจอใช้เวลาลดลง 50.0% ขยับ cursor ลดลง 46.2% วาดใหม่ทั้งจอลดลงเพียง 2.1% (ไม่ว่าเนื้อหาเป็นหน้าจอแบบ Norton Commander ข้อความไทย หรือจอว่าง) และเลื่อนจอไม่ต่างกัน เหตุผลคือการอัปเดตเล็กๆ เสียเวลาไปกับการเทียบจอเดิมซึ่งรุ่น 386 ทำได้ครึ่งเดียว ส่วนการวาดทั้งจอเสียเวลาไปกับการเขียนไบต์ลง VGA ซึ่งสองรุ่นเหมือนกัน ผลนี้มาจากตัวจำลอง ไม่ได้วัดบนเครื่องจริง ดู [docs/BENCHMARK.md](docs/BENCHMARK.md)

ผลเทียบก่อน–หลังรุ่น 3.31 ใน DOSBox-X: วาดใหม่ทั้งจอใช้เวลาลดลง 6.1% สำหรับ GTHAI และ 6.3% สำหรับ GTHAI386 ส่วนตรวจจอเดิมในรุ่น 386 ลดลง 48.9% ดูเงื่อนไขใน [รายงานทดสอบ](docs/BENCHMARK.md)

รายละเอียดสำหรับโปรแกรม DOS ที่ต้องการเรียกไดรเวอร์อยู่ใน [API.md](API.md) โดยมีข้อจำกัดของ API เดิมที่ยังไม่ได้ทดสอบหรือแก้ครบทุกคำสั่ง

การเลือกรหัสเกษตรใช้กับข้อมูลที่แป้นพิมพ์ส่งออกด้วย ตั้งแต่ 3.35 อักษรไทยจะถูกแปลงจาก สมอ. เป็นเกษตรก่อนส่งให้โปรแกรม ส่วนตอนวาดจอจะแปลงเกษตรกลับเป็น สมอ. ข้อจำกัดตารางเดิม: ไม่มีรหัสเกษตรสำหรับ “ๅ” (E5h) จึงส่ง FFh ตามพฤติกรรม VTHAI 2.42 อักษรนี้ยังไม่มีรหัสเกษตรตรงตัวในตาราง
