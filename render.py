"""Run with gh authenticated and Pillow installed."""
import base64
import json
import subprocess
from pathlib import Path
from PIL import Image, ImageOps

assets = Path("assets")
query = """{user(login:"Dr-RishTheFish"){
  contributionsCollection {contributionCalendar {
    totalContributions weeks {contributionDays {weekday contributionCount}}
  }}
}}"""
data = json.loads(subprocess.check_output(["gh","api","graphql","-f","query="+query]))
calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]

def save(name, height, body):
    (assets / (name+".svg")).write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="960" height="{height}" viewBox="0 0 960 {height}">
<style>text{{font-family:Menlo,Consolas,monospace}}@media(prefers-reduced-motion:reduce){{.moving{{display:none}}}}</style>
{body}
</svg>""")

art = base64.b64encode((assets/"workbench.png").read_bytes()).decode()
hero = f"""<clipPath id="frame"><rect width="960" height="440" rx="22"/></clipPath>
<image width="960" height="440" clip-path="url(#frame)" style="image-rendering:pixelated" xlink:href="data:image/png;base64,{art}"/>
<text x="42" y="60" fill="#101c2b" font-size="21">@Dr-RishTheFish</text>"""
letters = dict(R=[30,17,17,30,20,18,17],I=[31,4,4,4,4,4,31],
 S=[15,16,16,14,1,1,30],H=[17,17,17,31,17,17,17],
 A=[14,17,17,31,17,17,17],B=[30,17,17,30,17,17,30],
 O=[14,17,17,17,17,17,14])
x = 42
for letter in "RISHAB OHRI":
    if letter == " ":
        x += 23
        continue
    for y,row in enumerate(letters[letter]):
        for bit in range(5):
            if row & (16 >> bit):
                hero += f'<rect x="{x+bit*9}" y="{89+y*9}" width="8" height="8" rx="1" fill="#101c2b"/>'
    x += 54
hero += f"""<rect x="{x}" y="136" width="16" height="16" fill="#ff601b"/>
<text x="42" y="199" font-size="24" fill="#101c2b">Computer Engineering · UT Dallas</text>
<g class="moving" fill="#fff"><path d="M464 343h10v-10h5v10h10v5h-10v10h-5v-10h-10Z">
<animate attributeName="opacity" values="0;1;0;0" dur="4s" repeatCount="indefinite"/></path></g>"""
save("desk",440,hero)

portrait = ImageOps.autocontrast(Image.open(assets/"portrait.webp").convert("L").crop((160,50,1120,1010)).resize((64,56)))
panel = """<rect width="960" height="510" rx="22" fill="#101c2b"/>
<circle cx="32" cy="29" r="6" fill="#ff601b"/><circle cx="53" cy="29" r="6" fill="#ffd18e"/><circle cx="74" cy="29" r="6" fill="#70e2cb"/>
<text x="480" y="35" text-anchor="middle" font-size="17" fill="#fcfcfa">rishab@dallas ~ % whoami</text>
<g fill="#8bdfd2" font-size="11" xml:space="preserve">"""
for y in range(56):
    for x in range(64):
        r = round(2.48*(portrait.getpixel((x,y))/255)**0.65, 1)
        if r:
            panel += f'<circle cx="{32+5*x}" cy="{58+5*y}" r="{r}"/>'
panel += """</g><g class="moving"><rect x="28" y="55" width="322" height="2" fill="#95ffdf">
<animate attributeName="y" values="55;338;55" dur="7s" repeatCount="indefinite"/></rect></g>"""
for i,(key,value) in enumerate([
 ("Name","Rishab Ohri"),("Degree","BS, Computer Engineering"),("Class","Spring 2028"),
 ("Apps","SwiftUI · Core Audio"),("Robotics","Embedded C · MSP432"),("Logic","Verilog · Vivado"),
 ("GitHub",f'{calendar["totalContributions"]} contributions in 12 months')]):
    panel += f'<text x="391" y="{89+i*38}" font-size="20" fill="#81dfce">{key}</text><text x="520" y="{89+i*38}" font-size="20" fill="#fcfcfa">{value}</text>'
weeks = calendar["weeks"]
step = 17
left = (960-step*(len(weeks)-1))/2
for i,week in enumerate(weeks):
    for day in week["contributionDays"]:
        n = day["contributionCount"]
        color = ["#233649","#28655f","#389c90","#71dfc9","#ff884f"][min(n,4)]
        panel += f'<rect x="{left+i*step-7}" y="{363+day["weekday"]*step}" width="14" height="14" rx="3" fill="{color}"/>'
# A single continuous route covers the seven rows, then reveals the grid again.
right = 960-left
path = f"M{left} 370" + "".join(f' H{right if i%2==0 else left}' + (" v17" if i<6 else "") for i in range(7))
panel += f"""<g class="moving" opacity="0">
<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.18;0.2;0.94;1" dur="28s" repeatCount="indefinite"/>
<path d="{path}" stroke="#101c2b" stroke-width="16" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1">
<animate attributeName="stroke-dashoffset" values="1;1;0;0" keyTimes="0;0.2;0.94;1" dur="28s" repeatCount="indefinite"/></path>
<g><animateMotion path="{path}" dur="28s" calcMode="linear" keyPoints="0;0;1;1" keyTimes="0;0.2;0.94;1" rotate="auto" repeatCount="indefinite"/>
<circle r="14" fill="#101c2b" stroke="#fcfcfa" stroke-width="2"/>
<circle r="10" fill="#ff601b"/><rect x="-6" y="-7" width="9" height="14" rx="2" fill="#101c2b"/>
<circle cx="7" r="2" fill="white"/></g></g>"""
save("scan",510,panel)
