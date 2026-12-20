import re
a = "19.12.2026"
b = "19a12b2026"
g = "Старт 25.01.2027, оффер 15.04.2027"
t = "+7 (999) 123-45-67"
html = "<i>Первый</i> текст <i>Второй</i>"
c = re.search(r"\d{2}\.\d{2}\.\d{4}", a)
if c:
    print(c.group())
else:
    print(c)

v = re.findall(r"\d{2}\.\d{2}\.\d{4}", g)
print(v)

n = re.sub(r"\D", "", t)
print(n)

print(re.findall(r"<i>.*</i>", html))
print(re.findall(r"<i>.*?</i>", html))
print(re.findall(r"<i>(.*?)</i>", html))
    