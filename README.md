# MAC Changer / تغيير عنوان MAC

A Python script to change MAC addresses using the `ip` command.
سكريبت بايثون لتغيير عناوين MAC باستخدام أمر `ip`.

---

## English Documentation

### Description
This script allows you to change the MAC address of a network interface on Linux systems using the modern `ip` command instead of the deprecated `ifconfig`.

### Requirements
- Python 3
- Root privileges (use `sudo`)
- `ip` command (usually pre-installed on Linux)

### Installation
```bash
git clone https://github.com/MustafaZoghayer/MAC-Changer.git
cd MAC-Changer
```

### Usage
```bash
sudo python3 mac_changer.py -i eth0 -m 00:11:22:33:44:55
```

### Options
| Short | Long | Description |
|-------|------|-------------|
| `-i` | `--interface` | Network interface name (e.g. `eth0`, `wlan0`) |
| `-m` | `--mac` | New MAC address (e.g. `00:11:22:33:44:55`) |

### Examples
Change MAC for `eth0`:
```bash
sudo python3 mac_changer.py -i eth0 -m aa:bb:cc:dd:ee:ff
```

Change MAC for `wlan0`:
```bash
sudo python3 mac_changer.py -i wlan0 -m 00:11:22:33:44:55
```

Verify the change:
```bash
ip link show eth0
```

### Notes
- You must run this script with root privileges.
- The network interface will be temporarily brought down during the MAC change.
- Make sure the MAC address format is correct: `XX:XX:XX:XX:XX:XX` (hexadecimal only).

---

## التوثيق باللغة العربية

### الوصف
هذا السكربت يسمح لك بتغيير عنوان MAC لواجهة شبكية على أنظمة لينكس باستخدام الأمر الحديث `ip` بدلاً من الأمر القديم `ifconfig`.

### المتطلبات
- بايثون 3
- صلاحيات جذر (استخدم `sudo`)
- أمر `ip` (مثبت عادةً على لينكس افتراضياً)

### التثبيت
```bash
git clone https://github.com/MustafaZoghayer/MAC-Changer.git
cd MAC-Changer
```

### الاستخدام
```bash
sudo python3 mac_changer.py -i eth0 -m 00:11:22:33:44:55
```

### الخيارات
| مختصر | طويل | الوصف |
|-------|------|------|
| `-i` | `--interface` | اسم الواجهة الشبكية (مثلاً `eth0`، `wlan0`) |
| `-m` | `--mac` | عنوان MAC الجديد (مثلاً `00:11:22:33:44:55`) |

### أمثلة
تغيير عنوان MAC للواجهة `eth0`:
```bash
sudo python3 mac_changer.py -i eth0 -m aa:bb:cc:dd:ee:ff
```

تغيير عنوان MAC للواجهة `wlan0`:
```bash
sudo python3 mac_changer.py -i wlan0 -m 00:11:22:33:44:55
```

للتحقق من التغيير:
```bash
ip link show eth0
```

### ملاحظات
- يجب تشغيل السكربت بصلاحيات الجذر (root).
- سيتم إغلاق الواجهة الشبكية مؤقتاً أثناء تغيير عنوان MAC.
- تأكد من صيغة عنوان MAC الصحيحة: `XX:XX:XX:XX:XX:XX` (أرقام سادسة عشرية فقط).

---

## License / الرخصة

This project is open source. Feel free to use, modify, and distribute.
هذا المشروع مفتوح المصدر. يمكنك استخدامه وتعديله وتوزيعه بحرية.
