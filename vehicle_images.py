"""
Inline SVG vehicle illustrations for each vehicle in the fleet.
get_vehicle_svg(vehicle_id, color) → SVG string
"""

# ── Per-vehicle SVGs ──────────────────────────────────────────────────────────

_SWIFT_DZIRE = """
<svg viewBox="0 0 220 100" xmlns="http://www.w3.org/2000/svg">
  <!-- Shadow -->
  <ellipse cx="110" cy="92" rx="85" ry="6" fill="#000" opacity="0.3"/>
  <!-- Body -->
  <path d="M30 65 Q32 45 55 38 L80 28 Q100 20 130 20 L160 22 Q185 25 192 40 L198 65 Z"
        fill="{color}" stroke="#222" stroke-width="1.5"/>
  <!-- Roof -->
  <path d="M70 38 Q90 18 130 18 L158 20 Q178 23 185 38 Z"
        fill="{roof}" stroke="#222" stroke-width="1"/>
  <!-- Windshield -->
  <path d="M75 37 Q92 20 128 19 L155 21 Q172 24 178 37 Z" fill="#a8d8ea" opacity="0.7"/>
  <!-- Rear window -->
  <path d="M72 38 L80 28 Q70 32 65 40 Z" fill="#a8d8ea" opacity="0.6"/>
  <!-- Front bumper -->
  <path d="M192 58 L202 58 Q208 60 208 67 L198 67 Z" fill="{dark}" stroke="#111" stroke-width="1"/>
  <!-- Rear bumper -->
  <path d="M30 58 L18 58 Q12 61 12 68 L30 68 Z" fill="{dark}" stroke="#111" stroke-width="1"/>
  <!-- Headlight -->
  <ellipse cx="196" cy="54" rx="6" ry="4" fill="#fffde7" stroke="#ccc" stroke-width="0.8"/>
  <ellipse cx="196" cy="54" rx="3" ry="2" fill="#fff9c4"/>
  <!-- Tail light -->
  <ellipse cx="22" cy="54" rx="5" ry="3.5" fill="#ef5350" stroke="#b71c1c" stroke-width="0.8"/>
  <!-- Wheels -->
  <circle cx="60" cy="72" r="14" fill="#1a1a2e" stroke="#333" stroke-width="2"/>
  <circle cx="60" cy="72" r="9"  fill="#2d2d44"/>
  <circle cx="60" cy="72" r="4"  fill="#888"/>
  <circle cx="158" cy="72" r="14" fill="#1a1a2e" stroke="#333" stroke-width="2"/>
  <circle cx="158" cy="72" r="9"  fill="#2d2d44"/>
  <circle cx="158" cy="72" r="4"  fill="#888"/>
  <!-- Door lines -->
  <line x1="115" y1="25" x2="115" y2="66" stroke="#222" stroke-width="0.8" opacity="0.5"/>
  <line x1="145" y1="24" x2="145" y2="66" stroke="#222" stroke-width="0.8" opacity="0.4"/>
  <!-- Door handles -->
  <rect x="120" y="46" width="10" height="2.5" rx="1" fill="#999"/>
  <rect x="150" y="46" width="10" height="2.5" rx="1" fill="#999"/>
</svg>
"""

_CRETA = """
<svg viewBox="0 0 240 105" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="120" cy="98" rx="95" ry="6" fill="#000" opacity="0.28"/>
  <!-- Body tall SUV -->
  <path d="M25 70 Q26 46 48 36 L75 26 Q100 18 135 18 L170 20 Q200 24 210 42 L218 70 Z"
        fill="{color}" stroke="#222" stroke-width="1.5"/>
  <!-- Roof rack line -->
  <rect x="80" y="17" width="95" height="3" rx="1.5" fill="{dark}" opacity="0.6"/>
  <!-- Windshield -->
  <path d="M78 36 Q96 18 132 17 L168 19 Q192 23 202 36 Z" fill="#a8d8ea" opacity="0.65"/>
  <!-- Rear glass -->
  <path d="M28 36 L38 26 Q30 30 26 40 Z" fill="#a8d8ea" opacity="0.55"/>
  <!-- Bumpers -->
  <path d="M210 60 L222 60 Q228 63 228 72 L218 72 Z" fill="{dark}"/>
  <path d="M25 60 L13 60 Q7 63 7 72 L25 72 Z" fill="{dark}"/>
  <!-- Skid plate front -->
  <rect x="210" y="68" width="18" height="5" rx="1" fill="#555"/>
  <rect x="12"  y="68" width="18" height="5" rx="1" fill="#555"/>
  <!-- Headlight angular -->
  <polygon points="208,46 220,46 222,56 208,56" fill="#fffde7" stroke="#ccc" stroke-width="0.8"/>
  <polygon points="210,48 218,48 219,54 210,54" fill="#fff9c4"/>
  <!-- DRL strip -->
  <line x1="208" y1="46" x2="220" y2="46" stroke="#4fc3f7" stroke-width="2"/>
  <!-- Tail light -->
  <polygon points="18,46 26,46 26,58 18,58" fill="#ef5350" stroke="#b71c1c" stroke-width="0.8"/>
  <!-- Wheels large -->
  <circle cx="62"  cy="76" r="16" fill="#1a1a2e" stroke="#444" stroke-width="2.5"/>
  <circle cx="62"  cy="76" r="10" fill="#2d2d44"/>
  <circle cx="62"  cy="76" r="4.5" fill="#888"/>
  <circle cx="175" cy="76" r="16" fill="#1a1a2e" stroke="#444" stroke-width="2.5"/>
  <circle cx="175" cy="76" r="10" fill="#2d2d44"/>
  <circle cx="175" cy="76" r="4.5" fill="#888"/>
  <!-- Door lines -->
  <line x1="120" y1="22" x2="120" y2="70" stroke="#222" stroke-width="0.8" opacity="0.5"/>
  <line x1="155" y1="21" x2="155" y2="70" stroke="#222" stroke-width="0.8" opacity="0.4"/>
  <rect x="126" y="48" width="11" height="2.5" rx="1" fill="#aaa"/>
  <rect x="161" y="48" width="11" height="2.5" rx="1" fill="#aaa"/>
</svg>
"""

_NEXON_EV = """
<svg viewBox="0 0 240 105" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="120" cy="98" rx="90" ry="6" fill="#000" opacity="0.28"/>
  <!-- Body -->
  <path d="M28 70 Q29 46 50 36 L76 26 Q102 18 136 18 L170 20 Q198 24 208 42 L215 70 Z"
        fill="{color}" stroke="#1a237e" stroke-width="1.5"/>
  <!-- EV blue accent strip -->
  <path d="M50 36 L76 26 Q102 18 136 18 L170 20 L165 26 Q130 24 100 26 L72 33 Z"
        fill="#1565c0" opacity="0.5"/>
  <!-- Windshield -->
  <path d="M78 36 Q97 18 134 17 L168 19 Q190 23 200 36 Z" fill="#b3e5fc" opacity="0.7"/>
  <!-- Rear glass -->
  <path d="M30 36 L42 26 Q32 30 28 41 Z" fill="#b3e5fc" opacity="0.6"/>
  <!-- Bumpers -->
  <path d="M208 60 L220 60 Q226 63 226 72 L215 72 Z" fill="#0d47a1"/>
  <path d="M28 60 L16 60 Q10 63 10 72 L28 72 Z" fill="#0d47a1"/>
  <!-- EV charge port -->
  <rect x="13" y="50" width="5" height="7" rx="1" fill="#4fc3f7" stroke="#0288d1" stroke-width="0.8"/>
  <!-- Headlights with LED strip -->
  <polygon points="207,46 219,46 221,58 207,58" fill="#e3f2fd" stroke="#90caf9" stroke-width="0.8"/>
  <line x1="207" y1="46" x2="219" y2="46" stroke="#4fc3f7" stroke-width="2.5"/>
  <!-- EV badge -->
  <rect x="130" y="60" width="22" height="9" rx="2" fill="#1565c0"/>
  <text x="141" y="68" font-size="6" font-family="sans-serif" fill="#4fc3f7"
        text-anchor="middle" font-weight="bold">EV</text>
  <!-- Tail light -->
  <polygon points="20,46 28,46 28,58 20,58" fill="#ef5350" stroke="#b71c1c" stroke-width="0.8"/>
  <!-- Wheels -->
  <circle cx="64"  cy="76" r="16" fill="#1a1a2e" stroke="#444" stroke-width="2.5"/>
  <circle cx="64"  cy="76" r="10" fill="#263238"/>
  <circle cx="64"  cy="76" r="4.5" fill="#90caf9"/>
  <circle cx="172" cy="76" r="16" fill="#1a1a2e" stroke="#444" stroke-width="2.5"/>
  <circle cx="172" cy="76" r="10" fill="#263238"/>
  <circle cx="172" cy="76" r="4.5" fill="#90caf9"/>
  <line x1="120" y1="22" x2="120" y2="70" stroke="#1a237e" stroke-width="0.8" opacity="0.5"/>
  <line x1="153" y1="21" x2="153" y2="70" stroke="#1a237e" stroke-width="0.8" opacity="0.4"/>
</svg>
"""

_BOLERO = """
<svg viewBox="0 0 250 110" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="125" cy="104" rx="100" ry="6" fill="#000" opacity="0.3"/>
  <!-- Body boxy MUV -->
  <path d="M22 75 L22 38 Q24 28 40 26 L80 22 L190 22 Q210 24 218 36 L222 75 Z"
        fill="{color}" stroke="#333" stroke-width="1.5"/>
  <!-- Roof flat -->
  <rect x="22" y="22" width="200" height="5" rx="2" fill="{dark}"/>
  <!-- Windshield -->
  <path d="M42 27 L42 38 Q50 22 80 22 L80 27 Z" fill="#b0bec5" opacity="0.6"/>
  <path d="M80 22 L190 22 L190 38 L80 38 Z" fill="#b0bec5" opacity="0.55"/>
  <!-- Rear glass -->
  <rect x="22" y="27" width="19" height="11" rx="1" fill="#b0bec5" opacity="0.5"/>
  <!-- Bumpers sturdy -->
  <rect x="218" y="58" width="18" height="22" rx="2" fill="#444"/>
  <rect x="4"   y="58" width="18" height="22" rx="2" fill="#444"/>
  <!-- Headlights square -->
  <rect x="208" y="44" width="14" height="10" rx="1" fill="#fffde7" stroke="#ccc" stroke-width="0.8"/>
  <rect x="210" y="46" width="10" height="6"  rx="0.5" fill="#fff9c4"/>
  <!-- Tail lights -->
  <rect x="20" y="44" width="10" height="10" rx="1" fill="#ef5350" stroke="#b71c1c"/>
  <!-- Door lines 3 doors -->
  <line x1="100" y1="22" x2="100" y2="76" stroke="#333" stroke-width="0.8" opacity="0.5"/>
  <line x1="140" y1="22" x2="140" y2="76" stroke="#333" stroke-width="0.8" opacity="0.5"/>
  <line x1="180" y1="22" x2="180" y2="76" stroke="#333" stroke-width="0.8" opacity="0.4"/>
  <!-- Door handles -->
  <rect x="108" y="50" width="10" height="2.5" rx="1" fill="#aaa"/>
  <rect x="148" y="50" width="10" height="2.5" rx="1" fill="#aaa"/>
  <rect x="185" y="50" width="10" height="2.5" rx="1" fill="#aaa"/>
  <!-- Wheels large off-road -->
  <circle cx="62"  cy="82" r="18" fill="#1a1a2e" stroke="#555" stroke-width="3"/>
  <circle cx="62"  cy="82" r="11" fill="#2d2d44"/>
  <circle cx="62"  cy="82" r="5"  fill="#888"/>
  <circle cx="182" cy="82" r="18" fill="#1a1a2e" stroke="#555" stroke-width="3"/>
  <circle cx="182" cy="82" r="11" fill="#2d2d44"/>
  <circle cx="182" cy="82" r="5"  fill="#888"/>
</svg>
"""

_HONDA_CITY = """
<svg viewBox="0 0 230 100" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="115" cy="93" rx="88" ry="6" fill="#000" opacity="0.28"/>
  <!-- Body sleek sedan -->
  <path d="M28 66 Q30 46 52 38 L78 27 Q103 19 132 19 L165 21 Q190 26 200 44 L206 66 Z"
        fill="{color}" stroke="#222" stroke-width="1.5"/>
  <!-- Roof curved -->
  <path d="M72 38 Q92 17 130 17 L163 19 Q183 23 192 38 Z"
        fill="{roof}" stroke="#222" stroke-width="0.8"/>
  <!-- Windshield -->
  <path d="M76 37 Q94 18 129 17 L161 19 Q179 23 188 37 Z" fill="#b3e5fc" opacity="0.65"/>
  <!-- Bumpers sporty -->
  <path d="M200 56 L214 56 Q220 59 220 67 L206 67 Z" fill="{dark}" stroke="#111" stroke-width="1"/>
  <path d="M28 56 L14 56 Q8 59 8 67 L28 67 Z" fill="{dark}" stroke="#111" stroke-width="1"/>
  <!-- Headlights slim -->
  <path d="M200 48 L214 50 L214 58 L200 57 Z" fill="#fffde7" stroke="#ccc" stroke-width="0.8"/>
  <line x1="200" y1="48" x2="214" y2="50" stroke="#ff6f00" stroke-width="1.5"/>
  <!-- Tail lights slim -->
  <path d="M28 48 L14 50 L14 58 L28 57 Z" fill="#ef5350" stroke="#b71c1c" stroke-width="0.8"/>
  <!-- Honda H badge -->
  <circle cx="207" cy="43" r="5" fill="{dark}" stroke="#aaa" stroke-width="0.8"/>
  <text x="207" y="46" font-size="5" font-family="sans-serif" fill="#ddd"
        text-anchor="middle" font-weight="bold">H</text>
  <!-- Wheels alloy -->
  <circle cx="60"  cy="73" r="14" fill="#1a1a2e" stroke="#555" stroke-width="2"/>
  <circle cx="60"  cy="73" r="9"  fill="#2d2d44"/>
  <circle cx="60"  cy="73" r="4"  fill="#90a4ae"/>
  <circle cx="163" cy="73" r="14" fill="#1a1a2e" stroke="#555" stroke-width="2"/>
  <circle cx="163" cy="73" r="9"  fill="#2d2d44"/>
  <circle cx="163" cy="73" r="4"  fill="#90a4ae"/>
  <!-- Door lines -->
  <line x1="116" y1="24" x2="116" y2="67" stroke="#222" stroke-width="0.8" opacity="0.5"/>
  <line x1="148" y1="23" x2="148" y2="67" stroke="#222" stroke-width="0.8" opacity="0.4"/>
  <rect x="122" y="45" width="10" height="2.5" rx="1" fill="#999"/>
  <rect x="154" y="45" width="10" height="2.5" rx="1" fill="#999"/>
</svg>
"""

_RE_CLASSIC = """
<svg viewBox="0 0 220 100" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="110" cy="94" rx="80" ry="5" fill="#000" opacity="0.3"/>
  <!-- Frame -->
  <line x1="60" y1="62" x2="155" y2="62" stroke="{dark}" stroke-width="4"/>
  <line x1="80" y1="35" x2="80"  y2="62" stroke="{dark}" stroke-width="3"/>
  <line x1="80" y1="35" x2="140" y2="62" stroke="{dark}" stroke-width="2.5"/>
  <!-- Tank classic teardrop -->
  <path d="M90 28 Q110 18 138 26 L145 45 Q125 52 98 48 Z"
        fill="{color}" stroke="#222" stroke-width="1.5"/>
  <!-- Tank pinstripe -->
  <path d="M95 32 Q112 24 135 30 L138 38 Q118 44 100 42 Z" fill="{roof}" opacity="0.5"/>
  <!-- Seat -->
  <path d="M98 48 Q118 44 148 46 L150 52 Q128 56 98 54 Z"
        fill="#2c2c2c" stroke="#111" stroke-width="1"/>
  <!-- Rear fender -->
  <path d="M148 52 Q162 54 168 62 L158 62 Q152 58 148 56 Z" fill="{dark}"/>
  <!-- Front fork -->
  <line x1="68" y1="35" x2="55" y2="65" stroke="{dark}" stroke-width="3"/>
  <line x1="72" y1="35" x2="59" y2="65" stroke="{dark}" stroke-width="2"/>
  <!-- Handlebar -->
  <line x1="60" y1="35" x2="82" y2="33" stroke="{dark}" stroke-width="3"/>
  <circle cx="60" cy="35" r="3" fill="#555"/>
  <circle cx="82" cy="33" r="3" fill="#555"/>
  <!-- Headlight round -->
  <circle cx="52" cy="44" r="9" fill="#fffde7" stroke="#aaa" stroke-width="1.5"/>
  <circle cx="52" cy="44" r="5" fill="#fff9c4"/>
  <!-- Tail light -->
  <circle cx="168" cy="58" r="5" fill="#ef5350" stroke="#b71c1c" stroke-width="1"/>
  <!-- Engine block -->
  <rect x="96" y="52" width="30" height="18" rx="3" fill="#333" stroke="#222" stroke-width="1"/>
  <rect x="101" y="56" width="8"  height="10" rx="1" fill="#444"/>
  <rect x="112" y="56" width="8"  height="10" rx="1" fill="#444"/>
  <!-- Exhaust -->
  <path d="M126 66 Q145 70 165 68" stroke="#888" stroke-width="3"
        fill="none" stroke-linecap="round"/>
  <!-- Wheels spoked -->
  <circle cx="58"  cy="74" r="18" fill="none" stroke="#555" stroke-width="2.5"/>
  <circle cx="58"  cy="74" r="13" fill="none" stroke="#333" stroke-width="1.5"/>
  <circle cx="58"  cy="74" r="4"  fill="#888"/>
  {spokes_f}
  <circle cx="158" cy="74" r="18" fill="none" stroke="#555" stroke-width="2.5"/>
  <circle cx="158" cy="74" r="13" fill="none" stroke="#333" stroke-width="1.5"/>
  <circle cx="158" cy="74" r="4"  fill="#888"/>
  {spokes_r}
  <!-- RE badge -->
  <ellipse cx="118" cy="31" rx="8" ry="5" fill="#8B0000" stroke="#600" stroke-width="0.8"/>
  <text x="118" y="34" font-size="4.5" font-family="sans-serif" fill="#ffd700"
        text-anchor="middle" font-weight="bold">RE</text>
</svg>
"""

_KTM_DUKE = """
<svg viewBox="0 0 220 95" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="110" cy="90" rx="78" ry="5" fill="#000" opacity="0.3"/>
  <!-- Frame trellis -->
  <line x1="62" y1="55" x2="155" y2="55" stroke="#555" stroke-width="3.5"/>
  <line x1="85" y1="28" x2="85"  y2="55" stroke="#555" stroke-width="3"/>
  <line x1="85" y1="28" x2="140" y2="55" stroke="#555" stroke-width="2.5"/>
  <line x1="85" y1="42" x2="115" y2="32" stroke="#666" stroke-width="2"/>
  <!-- Tank angular -->
  <path d="M92 22 L138 22 L148 40 L130 48 L90 46 L82 32 Z"
        fill="{color}" stroke="#111" stroke-width="1.5"/>
  <!-- Orange accent stripe -->
  <path d="M95 22 L135 22 L138 28 L92 28 Z" fill="#ff6600" opacity="0.85"/>
  <!-- Seat flat -->
  <path d="M90 46 L148 44 L152 50 L90 52 Z" fill="#1a1a1a" stroke="#111" stroke-width="1"/>
  <!-- Front fork inverted -->
  <line x1="70" y1="28" x2="56" y2="60" stroke="#aaa" stroke-width="3.5"/>
  <line x1="74" y1="28" x2="60" y2="60" stroke="#888" stroke-width="2.5"/>
  <!-- Handlebar clip-on -->
  <line x1="64" y1="30" x2="86" y2="26" stroke="#555" stroke-width="2.5"/>
  <!-- Headlight angular LED -->
  <polygon points="48,36 64,32 66,46 50,48" fill="#fffde7" stroke="#ccc" stroke-width="1"/>
  <line x1="48" y1="36" x2="64" y2="32" stroke="#ff6600" stroke-width="2"/>
  <!-- KTM badge -->
  <rect x="108" y="28" width="20" height="10" rx="1" fill="#ff6600"/>
  <text x="118" y="36" font-size="6" font-family="sans-serif" fill="#fff"
        text-anchor="middle" font-weight="bold">KTM</text>
  <!-- Tail light -->
  <polygon points="152,44 162,42 164,50 154,52" fill="#ef5350" stroke="#b71c1c"/>
  <!-- Engine naked -->
  <path d="M90 52 L148 50 L150 64 L88 66 Z" fill="#222" stroke="#333" stroke-width="1"/>
  <rect x="96"  y="54" width="10" height="8" rx="1" fill="#444"/>
  <rect x="110" y="54" width="10" height="8" rx="1" fill="#444"/>
  <rect x="124" y="54" width="10" height="8" rx="1" fill="#444"/>
  <!-- Exhaust short upswept -->
  <path d="M148 62 Q162 60 170 52" stroke="#999" stroke-width="4"
        fill="none" stroke-linecap="round"/>
  <!-- Wheels supermoto -->
  <circle cx="58"  cy="72" r="17" fill="none" stroke="#ff6600" stroke-width="2.5"/>
  <circle cx="58"  cy="72" r="11" fill="#111"/>
  <circle cx="58"  cy="72" r="4"  fill="#888"/>
  <circle cx="158" cy="72" r="17" fill="none" stroke="#ff6600" stroke-width="2.5"/>
  <circle cx="158" cy="72" r="11" fill="#111"/>
  <circle cx="158" cy="72" r="4"  fill="#888"/>
</svg>
"""

_ACTIVA = """
<svg viewBox="0 0 200 95" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="100" cy="90" rx="72" ry="5" fill="#000" opacity="0.28"/>
  <!-- Step-through frame -->
  <path d="M75 50 Q78 65 88 68" stroke="{dark}" stroke-width="4" fill="none"/>
  <!-- Front apron -->
  <path d="M58 35 Q62 22 80 20 L90 22 Q85 35 78 42 L65 48 Z"
        fill="{color}" stroke="#222" stroke-width="1.2"/>
  <!-- Body rear -->
  <path d="M88 28 Q108 18 130 20 L145 28 Q148 42 145 52 L110 56 Q95 55 88 50 Z"
        fill="{color}" stroke="#222" stroke-width="1.2"/>
  <!-- Seat -->
  <path d="M108 36 Q126 32 142 34 L144 44 Q126 48 108 46 Z"
        fill="#222" stroke="#111" stroke-width="1"/>
  <!-- Underseat storage -->
  <path d="M108 46 Q126 48 144 44 L143 52 Q125 56 108 54 Z" fill="{dark}" opacity="0.7"/>
  <!-- Front fork -->
  <line x1="66" y1="30" x2="54" y2="62" stroke="{dark}" stroke-width="3"/>
  <!-- Handlebar scooter -->
  <line x1="56" y1="30" x2="80" y2="28" stroke="{dark}" stroke-width="2.5"/>
  <circle cx="56" cy="30" r="2.5" fill="#555"/>
  <circle cx="80" cy="28" r="2.5" fill="#555"/>
  <!-- Headlight oval -->
  <ellipse cx="54" cy="38" rx="9" ry="7" fill="#fffde7" stroke="#ccc" stroke-width="1.2"/>
  <ellipse cx="54" cy="38" rx="5" ry="4" fill="#fff9c4"/>
  <!-- Wing mirror -->
  <line x1="58" y1="30" x2="52" y2="26" stroke="#888" stroke-width="1.5"/>
  <ellipse cx="50" cy="25" rx="4" ry="2.5" fill="#555"/>
  <!-- Tail light -->
  <ellipse cx="146" cy="46" rx="6" ry="4" fill="#ef5350" stroke="#b71c1c"/>
  <!-- Honda Wing badge -->
  <ellipse cx="116" cy="28" rx="9" ry="5" fill="#cc0000" stroke="#900" stroke-width="0.8"/>
  <text x="116" y="31" font-size="4" font-family="sans-serif" fill="#fff"
        text-anchor="middle" font-weight="bold">HONDA</text>
  <!-- Floorboard -->
  <rect x="76" y="60" width="35" height="5" rx="2" fill="{dark}"/>
  <!-- Exhaust -->
  <path d="M118 58 Q138 62 155 58" stroke="#888" stroke-width="3"
        fill="none" stroke-linecap="round"/>
  <!-- Wheels scooter small -->
  <circle cx="54"  cy="72" r="15" fill="none" stroke="#555" stroke-width="2.5"/>
  <circle cx="54"  cy="72" r="9"  fill="#1a1a2e"/>
  <circle cx="54"  cy="72" r="3.5" fill="#888"/>
  <circle cx="148" cy="72" r="15" fill="none" stroke="#555" stroke-width="2.5"/>
  <circle cx="148" cy="72" r="9"  fill="#1a1a2e"/>
  <circle cx="148" cy="72" r="3.5" fill="#888"/>
</svg>
"""

_PULSAR = """
<svg viewBox="0 0 215 95" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="107" cy="90" rx="76" ry="5" fill="#000" opacity="0.3"/>
  <!-- Frame -->
  <line x1="60" y1="58" x2="152" y2="58" stroke="#444" stroke-width="3.5"/>
  <line x1="82" y1="30" x2="82"  y2="58" stroke="#444" stroke-width="3"/>
  <line x1="82" y1="30" x2="136" y2="56" stroke="#444" stroke-width="2.5"/>
  <!-- Tank sporty -->
  <path d="M88 24 L136 24 L144 42 L128 50 L88 48 L80 34 Z"
        fill="{color}" stroke="#111" stroke-width="1.5"/>
  <path d="M92 24 L132 24 L134 30 L90 30 Z" fill="#c62828" opacity="0.75"/>
  <!-- Seat split -->
  <path d="M88 48 L144 46 L146 54 L88 56 Z" fill="#111" stroke="#000" stroke-width="1"/>
  <!-- Fairing front half -->
  <path d="M65 28 Q62 20 72 18 L84 20 L82 35 Z" fill="{color}" stroke="#222" stroke-width="1"/>
  <!-- Front fork -->
  <line x1="68" y1="30" x2="54" y2="62" stroke="#aaa" stroke-width="3"/>
  <line x1="72" y1="30" x2="58" y2="62" stroke="#888" stroke-width="2.5"/>
  <!-- Handlebar -->
  <line x1="62" y1="30" x2="84" y2="27" stroke="#555" stroke-width="2.5"/>
  <!-- Headlight twin pod -->
  <ellipse cx="54" cy="40" rx="8" ry="6" fill="#fffde7" stroke="#ccc"/>
  <ellipse cx="65" cy="36" rx="6" ry="4" fill="#fffde7" stroke="#ccc"/>
  <!-- Bajaj badge -->
  <rect x="106" y="30" width="18" height="9" rx="1.5" fill="#c62828"/>
  <text x="115" y="37" font-size="4.5" font-family="sans-serif" fill="#fff"
        text-anchor="middle" font-weight="bold">BAJAJ</text>
  <!-- Tail light -->
  <polygon points="146,46 158,44 160,52 148,54" fill="#ef5350" stroke="#b71c1c"/>
  <!-- Engine -->
  <rect x="88" y="54" width="32" height="16" rx="2" fill="#222" stroke="#333"/>
  <rect x="92" y="58" width="8"  height="8" rx="1" fill="#333"/>
  <rect x="104" y="58" width="8" height="8" rx="1" fill="#333"/>
  <!-- Exhaust low -->
  <path d="M120 68 Q140 72 158 68" stroke="#999" stroke-width="3.5"
        fill="none" stroke-linecap="round"/>
  <!-- Wheels alloy sport -->
  <circle cx="56"  cy="72" r="16" fill="none" stroke="#888" stroke-width="2.5"/>
  <circle cx="56"  cy="72" r="10" fill="#111"/>
  <circle cx="56"  cy="72" r="4"  fill="#888"/>
  <circle cx="155" cy="72" r="16" fill="none" stroke="#888" stroke-width="2.5"/>
  <circle cx="155" cy="72" r="10" fill="#111"/>
  <circle cx="155" cy="72" r="4"  fill="#888"/>
</svg>
"""

_HIMALAYAN = """
<svg viewBox="0 0 225 100" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="112" cy="95" rx="82" ry="5" fill="#000" opacity="0.3"/>
  <!-- Frame adventure -->
  <line x1="62"  y1="62" x2="158" y2="60" stroke="#555" stroke-width="4"/>
  <line x1="86"  y1="30" x2="86"  y2="62" stroke="#555" stroke-width="3.5"/>
  <line x1="86"  y1="30" x2="144" y2="60" stroke="#555" stroke-width="3"/>
  <!-- Tank adventure boxy -->
  <path d="M90 22 Q112 14 140 18 L152 36 L138 48 L90 50 L80 36 Z"
        fill="{color}" stroke="#222" stroke-width="1.5"/>
  <!-- Tank stripes -->
  <path d="M94 22 Q114 16 138 20 L140 26 L92 26 Z" fill="{roof}" opacity="0.5"/>
  <!-- Seat long -->
  <path d="M90 50 L152 48 L156 56 L90 58 Z" fill="#1a1a1a" stroke="#000" stroke-width="1"/>
  <!-- Windscreen -->
  <path d="M78 28 Q82 16 90 14 L96 16 L90 30 Z"
        fill="#b3e5fc" opacity="0.5" stroke="#aaa" stroke-width="0.8"/>
  <!-- Front fork long travel -->
  <line x1="70" y1="28" x2="54" y2="68" stroke="#bbb" stroke-width="4"/>
  <line x1="75" y1="28" x2="59" y2="68" stroke="#999" stroke-width="3"/>
  <!-- Fork guard -->
  <rect x="60" y="42" width="8" height="14" rx="2" fill="{color}" stroke="#222" stroke-width="0.8"/>
  <!-- Handlebar high -->
  <path d="M60 26 Q72 18 88 24" stroke="#555" stroke-width="3"
        fill="none" stroke-linecap="round"/>
  <!-- Headlight round -->
  <circle cx="54" cy="44" r="11" fill="#fffde7" stroke="#aaa" stroke-width="1.5"/>
  <circle cx="54" cy="44" r="6"  fill="#fff9c4"/>
  <!-- Headlight guard bars -->
  <line x1="44" y1="38" x2="64" y2="38" stroke="#888" stroke-width="1"/>
  <line x1="44" y1="44" x2="64" y2="44" stroke="#888" stroke-width="1"/>
  <!-- Himalayan badge -->
  <rect x="112" y="28" width="24" height="10" rx="2" fill="#1a3a1a" stroke="#2d6a2d"/>
  <text x="124" y="36" font-size="4.5" font-family="sans-serif" fill="#ffd700"
        text-anchor="middle" font-weight="bold">HIMALAYAN</text>
  <!-- Tail light -->
  <polygon points="154,48 166,46 168,56 156,58" fill="#ef5350" stroke="#b71c1c"/>
  <!-- Engine 411cc -->
  <rect x="90"  y="56" width="34" height="18" rx="3" fill="#222" stroke="#333"/>
  <rect x="95"  y="60" width="9"  height="10" rx="1" fill="#333"/>
  <rect x="108" y="60" width="9"  height="10" rx="1" fill="#333"/>
  <!-- Exhaust high adventure -->
  <path d="M124 70 Q148 68 165 56" stroke="#888" stroke-width="4"
        fill="none" stroke-linecap="round"/>
  <!-- Panniers -->
  <rect x="144" y="52" width="14" height="16" rx="2" fill="{dark}" stroke="#333" stroke-width="1"/>
  <!-- Wheels large knobby -->
  <circle cx="58"  cy="76" r="20" fill="none" stroke="#666" stroke-width="3"/>
  <circle cx="58"  cy="76" r="13" fill="#1a1a2e"/>
  <circle cx="58"  cy="76" r="5"  fill="#888"/>
  <circle cx="162" cy="76" r="20" fill="none" stroke="#666" stroke-width="3"/>
  <circle cx="162" cy="76" r="13" fill="#1a1a2e"/>
  <circle cx="162" cy="76" r="5"  fill="#888"/>
</svg>
"""


# ── Spoke generator ───────────────────────────────────────────────────────────

def _spokes(cx: float, cy: float, r_inner: float, r_outer: float, n: int = 10) -> str:
    import math
    lines = []
    for i in range(n):
        a = math.radians(i * 360 / n)
        x1 = cx + r_inner * math.cos(a)
        y1 = cy + r_inner * math.sin(a)
        x2 = cx + r_outer * math.cos(a)
        y2 = cy + r_outer * math.sin(a)
        lines.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" '
            f'x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="#666" stroke-width="1"/>'
        )
    return "\n".join(lines)


# ── Color palettes per vehicle ────────────────────────────────────────────────

_COLOR_MAP = {
    "C001": {"color": "#f5f5f5", "roof": "#e0e0e0", "dark": "#bdbdbd"},  # Pearl White
    "C002": {"color": "#9e9e9e", "roof": "#757575", "dark": "#616161"},  # Typhoon Silver
    "C003": {"color": "#fafafa", "roof": "#eeeeee", "dark": "#c0c0c0"},  # Pristine White
    "C004": {"color": "#c8b880", "roof": "#a89860", "dark": "#8a7a50"},  # Rocky Beige
    "C005": {"color": "#b0bec5", "roof": "#90a4ae", "dark": "#607d8b"},  # Lunar Silver
    "B001": {"color": "#1a1a1a", "roof": "#111111", "dark": "#0d0d0d"},  # Stealth Black
    "B002": {"color": "#e65100", "roof": "#bf360c", "dark": "#8d2d0b"},  # Orange
    "B003": {"color": "#f5f5f5", "roof": "#e0e0e0", "dark": "#bdbdbd"},  # Pearl White
    "B004": {"color": "#b71c1c", "roof": "#880e0e", "dark": "#5a0606"},  # Burnt Red
    "B005": {"color": "#212121", "roof": "#1a1a1a", "dark": "#111111"},  # Granite Black
}

_DEFAULT_CAR_COLORS  = {"color": "#78909c", "roof": "#546e7a", "dark": "#37474f"}
_DEFAULT_BIKE_COLORS = {"color": "#424242", "roof": "#212121", "dark": "#111111"}

# ── Template registry ─────────────────────────────────────────────────────────

_TEMPLATES = {
    "C001": _SWIFT_DZIRE,
    "C002": _CRETA,
    "C003": _NEXON_EV,
    "C004": _BOLERO,
    "C005": _HONDA_CITY,
    "B001": _RE_CLASSIC,
    "B002": _KTM_DUKE,
    "B003": _ACTIVA,
    "B004": _PULSAR,
    "B005": _HIMALAYAN,
}


# ── Public API ────────────────────────────────────────────────────────────────

def get_vehicle_svg(vehicle_id: str, is_car: bool = True) -> str:
    """Return a coloured SVG string for the given vehicle_id."""
    template = _TEMPLATES.get(vehicle_id,
                               _GENERIC_CAR if is_car else _GENERIC_BIKE)
    colors   = _COLOR_MAP.get(vehicle_id,
                               _DEFAULT_CAR_COLORS if is_car else _DEFAULT_BIKE_COLORS)

    svg = template

    # Inject spokes for RE Classic
    if "{spokes_f}" in svg:
        svg = svg.replace("{spokes_f}", _spokes(58,  74, 5, 13, 10))
        svg = svg.replace("{spokes_r}", _spokes(158, 74, 5, 13, 10))

    return (svg
            .replace("{color}", colors["color"])
            .replace("{roof}",  colors.get("roof", colors["color"]))
            .replace("{dark}",  colors["dark"]))


def vehicle_img_html(vehicle_id: str,
                     is_car: bool = True,
                     width: str = "100%",
                     height: str = "110px",
                     opacity: float = 1.0) -> str:
    """Return an HTML div with the SVG inside — paste into st.markdown()."""
    svg = get_vehicle_svg(vehicle_id, is_car)
    return (
        f'<div style="width:{width};height:{height};'
        f'display:flex;align-items:center;justify-content:center;'
        f'opacity:{opacity}">{svg}</div>'
    )


# Fallbacks for vehicles added after the seed data
_GENERIC_CAR  = _SWIFT_DZIRE
_GENERIC_BIKE = _RE_CLASSIC