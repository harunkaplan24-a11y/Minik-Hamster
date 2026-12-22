import html

def build_hamster_svg(mood="normal", hat="Yok", outfit="Yok", mustache="Yok", frame=0, food="", tapping=False):
    """A layered, softly shaded hamster illustration; accessories are independent layers."""
    blink = (frame % 115) in (0, 1, 2)
    eyes = (
        '<path d="M116 153 Q128 163 140 153" fill="none" stroke="#493027" stroke-width="5" stroke-linecap="round"/>'
        '<path d="M180 153 Q192 163 204 153" fill="none" stroke="#493027" stroke-width="5" stroke-linecap="round"/>'
        if blink else
        '<ellipse cx="128" cy="151" rx="12" ry="17" fill="#241914"/><ellipse cx="192" cy="151" rx="12" ry="17" fill="#241914"/><ellipse cx="124" cy="145" rx="4.5" ry="6" fill="#fff"/><ellipse cx="188" cy="145" rx="4.5" ry="6" fill="#fff"/><circle cx="133" cy="158" r="2.5" fill="#9b6b4e"/><circle cx="197" cy="158" r="2.5" fill="#9b6b4e"/>'
    )
    if mood == "sulk":
        mouth = '<path d="M148 205 Q160 191 172 205" fill="none" stroke="#684239" stroke-width="4" stroke-linecap="round"/>'
        brows = '<path d="M108 125 L137 132 M183 132 L212 125" stroke="#754b37" stroke-width="4" stroke-linecap="round"/>'
    elif mood == "hungry":
        mouth = '<ellipse cx="160" cy="205" rx="12" ry="16" fill="#592d2b"/><ellipse cx="160" cy="214" rx="7" ry="5" fill="#ef8b91"/>'
        brows = '<path d="M108 126 Q122 116 137 129 M183 129 Q198 116 212 126" fill="none" stroke="#754b37" stroke-width="3"/>'
    else:
        mouth = '<path d="M148 199 Q160 215 172 199" fill="none" stroke="#684239" stroke-width="4" stroke-linecap="round"/>'
        brows = ''
    hat_svg = ""
    if hat == "🎅 Yılbaşı şapkası":
        hat_svg = '<path d="M91 91 Q117 36 183 56 Q209 64 224 94 Q171 78 91 111Z" fill="url(#santa)"/><path d="M91 100 Q155 70 224 94" fill="none" stroke="#fff5e9" stroke-width="16" stroke-linecap="round"/><circle cx="226" cy="91" r="12" fill="#fff"/>'
    elif hat == "Silindir şapka":
        hat_svg = '<path d="M108 78 Q108 55 117 49 L200 49 Q211 58 211 78 L216 100 L101 100Z" fill="#25212a"/><path d="M101 88 L216 88 L222 101 L95 101Z" fill="#15131a"/><path d="M109 81 L210 81 L212 91 L106 91Z" fill="#b52b3a"/>'
    elif hat == "Kovboy şapkası":
        hat_svg = '<path d="M105 87 Q108 44 160 43 Q210 45 215 87 Q197 103 160 93 Q124 104 105 87Z" fill="#9a6235" stroke="#70452d" stroke-width="4"/><path d="M80 91 Q160 73 240 91 Q221 110 160 105 Q101 109 80 91Z" fill="#b57b45" stroke="#70452d" stroke-width="4"/><path d="M115 83 Q160 91 207 83" stroke="#e0b46d" stroke-width="7" fill="none"/>'
    elif hat == "Bere":
        hat_svg = '<path d="M100 95 Q96 39 158 38 Q220 38 220 95Z" fill="#438b69"/><path d="M96 86 Q159 76 223 86 L220 103 Q159 94 98 104Z" fill="#2f6d53"/><circle cx="159" cy="35" r="11" fill="#e7eee0"/>'
    elif hat == "Taç":
        hat_svg = '<path d="M105 91 L111 48 L143 72 L160 34 L178 72 L211 48 L216 96Z" fill="#f4c84d" stroke="#b47d20" stroke-width="5"/><circle cx="160" cy="53" r="7" fill="#e85d72"/>'
    clothes_svg = ""
    if outfit == "Kırmızı atkı":
        clothes_svg = '<path d="M102 229 Q159 250 218 226 L216 244 Q159 266 101 245Z" fill="#bd303c" stroke="#8e2430" stroke-width="3"/><path d="M192 239 L207 293 L187 297 L173 244Z" fill="#d9434b"/><path d="M111 236 L205 236" stroke="#fff1e5" stroke-width="4" stroke-dasharray="9 9"/>'
    elif outfit == "Papyon":
        clothes_svg = '<path d="M150 237 L125 220 L125 255Z M170 237 L195 220 L195 255Z" fill="#c72e43" stroke="#8f1e30" stroke-width="3"/><circle cx="160" cy="237" r="10" fill="#f0c44f"/>'
    elif outfit == "Mavi kazak":
        clothes_svg = '<path d="M101 244 Q160 267 219 244 L226 294 Q160 315 94 294Z" fill="#4b82b9" stroke="#315c8a" stroke-width="4"/><path d="M104 267 Q160 285 216 267" fill="none" stroke="#9fc6e5" stroke-width="5"/>'
    elif outfit == "Pelerin":
        clothes_svg = '<path d="M104 221 Q160 251 216 221 L236 301 Q160 326 84 301Z" fill="#7543a0" stroke="#512b78" stroke-width="4"/><path d="M142 231 L160 251 L178 231" fill="#e4bd4d"/>'
    elif outfit == "Yılbaşı kostümü":
        clothes_svg = '<path d="M100 242 Q160 263 220 242 L226 295 Q160 315 94 295Z" fill="#b92d38" stroke="#81202b" stroke-width="4"/><path d="M160 247 L160 302" stroke="#fff3e8" stroke-width="5"/><circle cx="160" cy="266" r="5" fill="#f4d16c"/><circle cx="160" cy="286" r="5" fill="#f4d16c"/>'
    moustache_svg = ""
    if mustache != "Yok":
        width = 7 if mustache == "Kalın bıyık" else 4
        if mustache == "Kıvrık bıyık":
            moustache_svg = f'<path d="M158 190 Q139 177 125 190 Q115 199 106 184 Q120 212 151 201 Q160 196 160 197 Q160 196 169 201 Q200 212 214 184 Q205 199 195 190 Q181 177 162 190" fill="#493027" stroke="#2f201c" stroke-width="2"/>'
        elif mustache == "Minik bıyık":
            moustache_svg = '<path d="M145 190 Q160 184 175 190" stroke="#493027" stroke-width="5" stroke-linecap="round"/>'
        else:
            moustache_svg = f'<path d="M158 190 Q136 180 119 192 Q108 202 98 189 Q116 220 151 201 L160 196 L169 201 Q204 220 222 189 Q212 202 201 192 Q184 180 162 190" fill="#493027" stroke="#2f201c" stroke-width="{width}"/>'
    # Ön patiler: normalde gövdenin önünde durur; acıkınca sağ pati havaya kalkıp masaya vurur.
    paw_lift = (frame % 18) if tapping else 0
    paw_y = 0
    if tapping:
        paw_y = -abs(12 - paw_lift) * 1.25
    paw_svg = f"""
      <ellipse cx="105" cy="278" rx="24" ry="16" fill="#f2d4b2" stroke="#b77b4b" stroke-width="3"/>
      <ellipse cx="215" cy="{278 + paw_y:.1f}" rx="25" ry="17" fill="#f7dfc3" stroke="#b77b4b" stroke-width="3"/>
      <path d="M202 {279 + paw_y:.1f} q5 7 10 0 M214 {281 + paw_y:.1f} q5 7 10 0 M226 {279 + paw_y:.1f} q5 7 10 0"
            fill="none" stroke="#d49a9a" stroke-width="2.5" stroke-linecap="round"/>
      <path d="M95 280 q5 7 10 0 M107 282 q5 7 10 0" fill="none" stroke="#d49a9a" stroke-width="2.5" stroke-linecap="round"/>
    """
    label = html.escape(food) if food else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="320" height="340" viewBox="0 0 320 340">
    <defs>
      <radialGradient id="fur" cx="43%" cy="30%" r="75%"><stop stop-color="#ffe0ae"/><stop offset=".48" stop-color="#d99a5d"/><stop offset="1" stop-color="#995b35"/></radialGradient>
      <radialGradient id="cream" cx="50%" cy="30%" r="75%"><stop stop-color="#fff9e9"/><stop offset=".72" stop-color="#f3dfc5"/><stop offset="1" stop-color="#d8b99b"/></radialGradient>
      <radialGradient id="ear" cx="45%" cy="35%"><stop stop-color="#f7b5a8"/><stop offset="1" stop-color="#b96f61"/></radialGradient>
      <radialGradient id="eye" cx="35%" cy="25%"><stop stop-color="#756052"/><stop offset=".35" stop-color="#201713"/><stop offset="1" stop-color="#050405"/></radialGradient>
      <linearGradient id="santa" x2="0" y2="1"><stop stop-color="#ff5554"/><stop offset="1" stop-color="#a9152d"/></linearGradient>
      <filter id="shadow" x="-30%" y="-30%" width="160%" height="170%"><feGaussianBlur stdDeviation="7"/></filter>
    </defs>
    <ellipse cx="160" cy="318" rx="93" ry="13" fill="#4b3022" opacity=".19" filter="url(#shadow)"/>
    <ellipse cx="109" cy="293" rx="27" ry="18" fill="#d49a68"/><ellipse cx="211" cy="293" rx="27" ry="18" fill="#d49a68"/>
    <ellipse cx="160" cy="221" rx="112" ry="103" fill="url(#fur)" stroke="#b77b4b" stroke-width="3"/>
    <ellipse cx="82" cy="105" rx="37" ry="43" fill="url(#fur)"/><ellipse cx="238" cy="105" rx="37" ry="43" fill="url(#fur)"/>
    <ellipse cx="83" cy="106" rx="23" ry="29" fill="url(#ear)"/><ellipse cx="237" cy="106" rx="23" ry="29" fill="url(#ear)"/>
    <ellipse cx="160" cy="224" rx="78" ry="81" fill="url(#cream)"/>
    <ellipse cx="104" cy="190" rx="27" ry="17" fill="#ef9b91" opacity=".45"/><ellipse cx="216" cy="190" rx="27" ry="17" fill="#ef9b91" opacity=".45"/>
    <path d="M71 164 Q78 115 116 119 M249 164 Q242 115 204 119" fill="none" stroke="#f9d4a6" stroke-width="8" stroke-linecap="round"/>
    {brows}{eyes}
    <ellipse cx="160" cy="181" rx="31" ry="23" fill="#fff1dc"/>
    <path d="M151 177 Q160 168 169 177 Q160 190 151 177Z" fill="#e8898e"/>
    <path d="M160 187 Q153 198 146 197 M160 187 Q167 198 174 197" fill="none" stroke="#8d5c4b" stroke-width="3" stroke-linecap="round"/>
    {mouth}
    <g fill="none" stroke="#fff2dc" stroke-width="2" opacity=".8">
      <path d="M88 204 l-28 -4 M90 214 l-30 5 M232 204 l28 -4 M230 214 l30 5"/>
      <path d="M67 228 l-10 2 M253 228 l10 2"/>
    </g>
    <g stroke="#f5d7b4" stroke-width="2" stroke-linecap="round" opacity=".65">
      <path d="M65 180 l-9 -12 M72 145 l-5 -13 M92 126 l-3 -10 M228 126 l3 -10 M248 145 l5 -13 M255 180 l9 -12"/>
      <path d="M65 248 l-9 7 M78 277 l-8 8 M102 300 l-5 8 M255 248 l9 7 M242 277 l8 8 M218 300 l5 8"/>
    </g>
    {moustache_svg}
    {clothes_svg}
    {paw_svg}
    {hat_svg}
    <text x="160" y="332" text-anchor="middle" font-family="Arial" font-size="12" font-weight="bold" fill="#8b6248">{label}</text>
    </svg>'''
