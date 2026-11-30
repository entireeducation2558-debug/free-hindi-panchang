हिन्दी पंचांग वेबसाइट — मल्टी-फाइल प्रोजेक्ट

फोल्डर संरचना:
- index.html                 मुख्य पंचांग पेज
- about.html                 हमारे बारे में
- contact.html               संपर्क पेज
- privacy-policy.html        गोपनीयता नीति
- disclaimer.html            अस्वीकरण
- terms-and-conditions.html  उपयोग की शर्तें
- editorial-policy.html      संपादकीय नीति
- assets/css/style.css       सभी पेजों की डिजाइन
- assets/js/site.js          साझा हेडर, फुटर, घड़ी और संपर्क फ़ॉर्म
- assets/js/panchang.js      पंचांग UI और अनुमानित क्लाइंट गणना
- backend/app.py             Flask + pyswisseph API का शुरुआती उदाहरण
- robots.txt                 क्रॉलर निर्देश
- sitemap.xml                साइटमैप
- ads.txt                    AdSense पब्लिशर लाइन के लिए placeholder

लोकल कंप्यूटर पर चलाएँ:
1. ZIP extract करें।
2. index.html पर डबल क्लिक करें या VS Code Live Server चलाएँ।
3. ऑनलाइन प्रकाशित करने से पहले YOUR-DOMAIN.example को अपने वास्तविक डोमेन से बदलें।
4. contact.html और privacy-policy.html में YOUR-EMAIL@example.com बदलें।
5. वेबसाइट की सामग्री, संपर्क विवरण, गणना और सभी लिंक स्वयं जाँचें।

AdSense तैयारी:
- ये आवश्यक/उपयोगी जानकारी वाले पेज टेम्पलेट हैं, स्वीकृति की गारंटी नहीं।
- Privacy Policy में अपने वास्तविक cookies, analytics, ads और data handling का विवरण रखें।
- About और Contact में वास्तविक संचालक/संपर्क जानकारी दें।
- खाली या placeholder पेज प्रकाशित न करें।
- मौलिक, उपयोगी और पर्याप्त सामग्री जोड़ें; केवल टूल/दोहराई सामग्री पर निर्भर न रहें।
- AdSense मिलने पर ही account से दिया गया सही ads.txt publisher record डालें।
- Google की वर्तमान Publisher Policies और AdSense eligibility शर्तें अलग से पढ़ें।

महत्वपूर्ण गणना सीमा:
यह फ्रंटएंड शैक्षिक अनुमान है; पूर्ण दृक सिद्धान्त पंचांग नहीं। पर्व-तिथि, तिथि समाप्ति, चन्द्रोदय, अमृत काल आदि के लिए उत्पादन-स्तर Swiss Ephemeris गणना, timezone handling और स्थानीय नियम लागू करने होंगे।
