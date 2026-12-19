DIGITAL WORLD QR PRINT - शुरुआती लोकल नेटवर्क डेमो

जरूरी:
1. Windows कंप्यूटर में Python 3.11 या नया इंस्टॉल करें।
   Install करते समय "Add Python to PATH" पर टिक लगाएँ।
2. कंप्यूटर और ग्राहक का मोबाइल एक ही Wi-Fi से जुड़े हों।
3. इस फोल्डर में START_DW_QR_PRINT.bat पर double-click करें।
4. पहली बार इंटरनेट चालू रखें ताकि जरूरी Python packages install हों।
5. काली स्क्रीन में Customer upload और Admin address दिखेगा।
6. कंप्यूटर में Admin address खोलें: http://कंप्यूटर-IP:5000/admin
7. शुरुआती Admin password: DW@12345
8. Admin में login करके QR Code बनाएं और उसे प्रिंट करें।
9. ग्राहक QR scan करके PDF/JPG/PNG भेजेगा।
10. Admin dashboard में फाइल खोलें, अपने printer से manually print करें और status बदलें।

महत्वपूर्ण सुरक्षा:
- यह शुरुआती DEMO है, अभी केवल एक कंप्यूटर पर चलने वाली अस्थायी ऑर्डर सूची है।
- ऑर्डर की सूची ऐप बंद होने पर रीसेट हो जाएगी; अपलोड की गई फाइलें uploads फोल्डर में रहेंगी।
- इसे इंटरनेट पर सार्वजनिक न करें। केवल अपने भरोसेमंद Wi-Fi/LAN पर चलाएँ।
- Admin password बदलने के लिए Windows में DW_ADMIN_PASSWORD environment variable सेट करें।
- वास्तविक ग्राहक डेटा लंबे समय तक न रखें; काम पूरा होने पर फाइलें सुरक्षित रूप से हटाएँ।
- अभी UPI/ऑनलाइन भुगतान, बिलिंग, ऑटो-प्रिंट और स्थायी डेटाबेस शामिल नहीं हैं।
- QR केवल उसी Wi-Fi नेटवर्क पर काम करेगा; मोबाइल डेटा से नहीं।

अगर Windows Firewall पूछे, तो केवल Private network पर access allow करें।
