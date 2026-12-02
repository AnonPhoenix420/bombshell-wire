import os

OUT_DIR = "the-voltage-and-the-void"
os.makedirs(OUT_DIR, exist_ok=True)
TOTAL_PAGES = 16

def pink(w):
    return f'<span style="color: #ff007f; text-shadow: 0 0 8px rgba(255,0,127,0.9); font-weight: bold;">{w}</span>'

def green(w):
    return f'<span style="color: #00ff66; text-shadow: 0 0 8px rgba(0,255,102,0.9); font-weight: bold;">{w}</span>'

def orange(w):
    return f'<span style="color: #ff9900; text-shadow: 0 0 8px rgba(255,153,0,0.9); font-weight: bold;">{w}</span>'

def p(text):
    text = (
        text.replace("cyph3r", green("cyph3r"))
        .replace("Cyph3r", green("Cyph3r"))
        .replace("cipher", green("cipher"))
        .replace("Cipher", green("Cipher"))
        .replace("HAARP", pink("HAARP"))
        .replace("DEWs", orange("DEWs"))
        .replace("DEW", orange("DEW"))
    )
    return f"        <p>{text}</p>"

def log(text):
    return f'        <div class="terminal-log">{text}</div>'

PAGES = {
    1: [
        p("The heavy blast doors of the Titan II missile silo slammed shut with a bone-rattling concussion as an orbital DEW beam swept across the ridge above. Scorched stone and vaporized resin choked the intake vents while red warning strobes pulsed across the damp concrete walls."),
        p("Phoenix dragged Marcus and Elena across the threshold just before the locking bolts drove home, sealing out the searing thermal wave outside. Soot coated their collars, and every ragged breath tasted of burnt copper and ozone."),
        log("[LOCKDOWN]: SILO 4 SEALED // EXTERIOR THERMAL SPIKE DETECTED // INTEGRITY 88%"),
        p("Elena collapsed against a steel equipment rack with a sharp gasp as white-hot pain tore through her injured thigh. The grazing DEW hit from the ridge had melted her tactical fabric against seared skin, leaving a dark, weeping burn."),
        p("Marcus knelt beside her on the grit-strewn floor with shaking hands, tearing open a trauma kit as blood and sweat slicked his palms. He pressed a sterile dressing firmly against her leg while her knuckles locked around his forearm.")
    ],
    2: [
        p("Phoenix didn't linger over the damage; he racked his rifle and swept the dim control bay as emergency CRTs flickered with jagged static. \"They've got us pinpointed—HAARP harmonics are punching straight through three hundred feet of bedrock to paint our signal.\""),
        p("A low, metallic thudding began to travel up through the concrete slab, steady and mechanical rather than seismic. Automated killer bots were dropping down the vertical hoist shaft."),
        log("[SENSOR GRID]: MULTIPLE HOSTILE CHASSIS DESCENDING ACCESS SHAFT B."),
        p("Elena bit her lip until it bled, forcing herself upright against the console despite the throbbing agony in her leg. \"Get the core wired before they breach—if cyph3r doesn't push through, the grid locks us out for good.\""),
        p("Marcus met her pale, fierce gaze across the dim room, feeling the raw weight of their survival tightening around every second on the clock.")
    ],
    3: [
        p("Phoenix pried open a subfloor conduit and jacked a shielded fiber line straight into the silo's primary bus as overhead pipes groaned under a distant strike. Fine gray dust sifted down onto their shoulders like ash."),
        p("\"Watch the ventilation ducts—they're seeding smart traps down the return lines,\" Phoenix warned, voice rough with grit and smoke. \"One stray pulse and they'll cook our remaining boards.\""),
        log("[ALERT]: RF TRIPWIRE SIGNATURE DETECTED IN VENTILATION BYPASS 02."),
        p("Using a bent steel strut as a brace, Elena dragged her weight forward on her good leg, jaw clenched against the fire in her thigh. \"Give me the frequency jammer—I'll draw them off the main line.\""),
        p("\"Elena, your leg—\" Marcus started, stopping short as her eyes locked onto his with a quiet resolve that left no room to argue.")
    ],
    4: [
        p("Elena pitched a signal decoy down the dark air duct and hit the deck as a chain of sharp blue-white flashes erupted inside the shaft. Hot shrapnel rattled against the sheet-metal louver above them."),
        p("The concussion knocked Marcus onto one knee and sent a fresh jolt of agony shooting up Elena's wounded leg. She leaned hard against the bulkhead, leaving a dark streak of blood on the concrete."),
        log("[BYPASS STATUS]: SMART TRAP CLUSTER DETONATED // VENT LINE CLEAR."),
        p("\"Line's clear—Marcus, start the compile!\" Phoenix barked, firing a controlled burst down the service corridor as the first heavy robotic frame lumbered into the light."),
        p("Twin red optics flared through the smoke as servo motors whined and heavy weapons aligned on the control room doorway.")
    ],
    5: [
        p("Marcus drove his fingers across the mechanical keys, feeding the cyph3r routine into the legacy guidance mainframes. Aging relays clicked furiously as green hex dumps scrolled across the phosphor screen."),
        p("Beyond the reinforced blast door, the high-pitched shriek of plasma torches bit into thick steel, showering the threshold with blinding orange sparks."),
        log("[PAYLOAD]: CYPH3R MODULE INJECTED INTO GUIDANCE CORE [NODE 04]."),
        p("\"Door's taking heavy cut!\" Phoenix shouted over the deafening screech, firing armor-piercing rounds that sparked off the lead killer bot's plating without dropping it."),
        p("Thick acrid smoke from scorched insulation filled the vault, stinging their eyes and burning raw in their lungs.")
    ],
    6: [
        p("Elena pulled herself up to the auxiliary breaker panel and patched her deck into the silo's high-voltage bus. \"I'm shunting reserve capacitor load into the local array—if we overdrive the HAARP feed, we can blind their orbital link.\""),
        p("\"Every DEW emitter in range will lock onto this grid the second that spikes!\" Marcus called back over the hum of charging coils."),
        log("[POWER BUS]: CAPACITOR BANK AT 380% LOAD // THERMAL RISE RAPID."),
        p("\"Then it buys the rest of the world time,\" Elena said quietly, her fingers brushing Marcus's hand for a brief second before returning to the switches."),
        p("Phoenix slammed a fresh magazine home, jaw set hard. \"Alright then—let's make the noise count.\"")
    ],
    7: [
        p("The warped blast door gave way with a screech of torn hinges as two killer bots pushed into the control room, rotary barrels spinning up with a menacing whine."),
        p("Pungent cordite and hot machine oil hung thick in the air as floor lights flickered and died one by one."),
        log("[BREACH]: HOSTILE UNITS INSIDE CONTROL PERIMETER."),
        p("Phoenix lunged forward and banked a fragmentation grenade off the pillar directly between the advancing frames before diving behind cover."),
        p("The blast tore the first bot apart in a shower of twisted struts and severed cables, while the second pushed through the smoke with its targeting laser fixed on Marcus.")
    ],
    8: [
        p("Elena raised her sidearm and fired three steady shots straight into the surviving bot's sensor housing, shattering its primary optics in a burst of sparks."),
        p("Blinded, the machine spun wildly and raked the ceiling with plasma fire, raining glowing slag across the consoles."),
        log("[HOSTILE UNIT]: OPTICAL ARRAY OFFLINE // ERRATIC FIRE DETECTED."),
        p("Marcus drove a heavy crowbar deep into the exposed actuator housing and wrenched until internal gears snapped with a metallic shriek."),
        p("The chassis convulsed once and crashed onto the floor, leaking dark hydraulic fluid across the scarred concrete.")
    ],
    9: [
        p("\"That's maybe ninety seconds before the hoist brings down more,\" Phoenix panted, wiping sweat and soot from his brow with one magazine left in his pouch."),
        p("On the main display, the cyph3r routine ticked past seventy-eight percent, chewing through external relay nodes one after another."),
        log("[TRANSFER]: CYPH3R PROPAGATION AT 78% // UPLINK LOCKED."),
        p("\"Satellite handoff is holding,\" Marcus said, voice tight with strain as the progress bar climbed."),
        p("A sudden, violent tremor shook the silo as kinetic strikes hammered the mountain slope directly above them.")
    ],
    10: [
        p("A heavy slab of reinforced concrete sheared from the upper gantry and smashed onto the secondary rack, burying it under rubble and dust."),
        p("Elena cried out as flying debris grazed her shoulder, staying on her feet only by bracing her weight against Marcus."),
        log("[STRUCTURAL]: UPPER SHAFT COLLAPSE // PRIMARY EXIT BLOCKED."),
        p("\"Upper elevator shaft is choked solid,\" Phoenix said grimly, shining his light up into the tangled steel and rock."),
        p("There was no climbing back out through the main shaft—only the terminal counting down and the walls closing in.")
    ],
    11: [
        p("Phoenix moved toward the lower sub-reactor hatch, checking the heavy manual wheel on the inner floodgate housing with a quiet, settled look."),
        p("\"If we don't drop the lower blast floodgate manually, the next shockwave will cave this entire control room in before the upload finishes,\" Phoenix said evenly."),
        p("\"Phoenix, no—you won't make it back through that seal in time!\" Marcus yelled, stepping forward before Phoenix stopped him with a firm hand."),
        log("[OVERRIDE]: FLOODGATE 09 REQUIRES MANUAL LOCKDOWN IN SUB-CORRIDOR."),
        p("\"Somebody has to spin the wheel, Marcus,\" Phoenix said with a faint, bitter nod. \"Keep moving and finish the job.\"")
    ],
    12: [
        p("Before Marcus could stop him, Phoenix sprinted down the narrow sub-corridor and hauled the heavy steel hatch shut, throwing the locking dogs from the far side."),
        p("\"Phoenix!\" Elena screamed, slamming her palm against the thick steel plate as the heavy bolts clanked home."),
        log("[SEALED]: SUB-CORRIDOR HATCH LOCKED FROM INTERIOR."),
        p("Through the reinforced slit, they saw Phoenix standing by the massive brass valve wheel, raising one hand in a final salute as charges rumbled deep below."),
        p("Grief hit Marcus like a physical blow, leaving his chest hollow and cold even as the fight raged on.")
    ],
    13: [
        p("A deep, thunderous roar shook the lower levels as Phoenix threw the manual floodgate, sacrificing his life in a brutal, crushing collapse so the control vault wouldn't cave in."),
        p("The shockwave rattled the room, yet the consoles stayed standing and the cyph3r upload pushed past ninety-two percent."),
        log("[FLOODGATE]: SEAL CONFIRMED // CONTROL VAULT STABILIZED // 92%."),
        p("Elena leaned against Marcus with tears cutting tracks through the soot on her face, her burnt leg throbbing with every heartbeat from the ordeal."),
        p("\"He held it,\" Marcus whispered, voice breaking as he stared at the sealed hatch where Phoenix had gone down.")
    ],
    14: [
        p("With steady, aching fingers, Marcus watched the final blocks of the cyph3r sequence lock into place across the glowing terminal."),
        p("Across the distant ridge, the high-frequency HAARP towers flickered and went dark as their control relays severed one by one."),
        log("[EXECUTION]: CYPH3R DEPLOYED // SUBNET ISOLATION AT 98%."),
        p("The oppressive hum that had haunted the air gave way to a heavy, ringing quiet as key machine relays dropped offline."),
        p("The cost had been devastating, yet the network's grip had finally been fractured.")
    ],
    15: [
        p("There was no celebrating in the ash—Kyle was gone, Phoenix had just died brutally behind the bulkhead, and Elena was running on fumes."),
        p("Marcus checked the severe DEW burn on her leg, seeing angry dark streaking spreading around the charred tissue."),
        log("[VITALS]: SEVERE THERMAL/RADIATION TRAUMA DETECTED // CARE URGENT."),
        p("\"We have to get you to medical shelter in Sector 9,\" Marcus said urgently as her breathing turned shallow."),
        p("\"Just keep moving, Marcus,\" Elena murmured weakly, holding onto his sleeve. \"We don't stop now.\"")
    ],
    16: [
        p("Marcus helped Elena settle beside the humming console and gathered what gear remained intact while the terminal blinked steady green."),
        p("Deep beneath the scarred earth, the battered silo stood quiet around the two survivors left standing."),
        log("[CHAPTER 08 COMPLETE]: TRANSIT TO SECTOR 09 INITIATED."),
        p("Marcus picked up his sidearm, bracing for the road ahead with Phoenix's brutal sacrifice behind them and Elena's survival still on the line."),
        p("Chapter 8 ended in the heavy stillness of the deep vault, with Marcus and Elena scarred, bleeding, and pushing into the next chapter.")
    ]
}

def render_page(page_num):
    tabs = []
    for i in range(1, TOTAL_PAGES + 1):
        active = " active" if i == page_num else ""
        tabs.append(f'<a href="chapter-8-page-{i}.html" class="page-tab{active}">P.{i}</a>')
    tabs_html = "\n        ".join(tabs)

    prev_href = f"chapter-8-page-{page_num - 1}.html" if page_num > 1 else "chapter-7-page-16.html"
    prev_label = "← Prev Page" if page_num > 1 else "← Ch. 7"
    next_href = f"chapter-8-page-{page_num + 1}.html" if page_num < TOTAL_PAGES else "chapter-9-page-1.html"
    next_label = "Next Page →" if page_num < TOTAL_PAGES else "Next Chapter →"

    body_blocks = "\n".join(PAGES[page_num])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Chapter 8: The Titan Silo Siege (Page {page_num}) | Bombshell Wire</title>
  <link rel="stylesheet" href="../style.css">
  <style>
    .page-tabs {{ display: flex; gap: 4px; flex-wrap: wrap; margin: 1.5rem 0; justify-content: center; }}
    .page-tab {{ padding: 6px 12px; background: #21262d; border: 1px solid var(--border-color); color: var(--text-main); text-decoration: none; font-family: monospace; font-size: 0.85rem; border-radius: 4px; }}
    .page-tab:hover {{ border-color: var(--terminal-green); color: var(--terminal-green); }}
    .page-tab.active {{ background: var(--terminal-green); color: #000; font-weight: bold; border-color: var(--terminal-green); }}
    .story-content {{ font-size: 1.05rem; line-height: 1.8; color: var(--text-main); }}
    .story-content p {{ margin-bottom: 1.4rem; }}
    .terminal-log {{ color: #00f3ff; margin: 1.5rem 0; font-family: monospace; font-weight: bold; }}
  </style>
</head>
<body>
  <header>
    <a href="../index.html" class="logo">🚨 BOMBSHELL WIRE</a>
    <nav>
      <ul>
        <li><a href="../index.html">Home</a></li>
        <li><a href="../articles.html">Investigations</a></li>
        <li><a href="../media.html">Video Drops</a></li>
      </ul>
    </nav>
  </header>

  <main>
    <article class="card">
      <h1>CHAPTER 8: THE TITAN SILO SIEGE</h1>
      <p>Page {page_num} of {TOTAL_PAGES} // Subterranean Sector 4</p>

      <div class="page-tabs">
        {tabs_html}
      </div>

      <div class="story-content">
{body_blocks}
      </div>

      <div class="page-navigation">
        <a href="{prev_href}" class="nav-btn">{prev_label}</a>
        <a href="index.html" class="nav-btn">Phantom Index</a>
        <a href="{next_href}" class="nav-btn">{next_label}</a>
      </div>
    </article>
  </main>

  <footer>
    THE VOLTAGE AND THE VOID // BOMBSHELL WIRE ARCHIVE
  </footer>
</body>
</html>
"""

for num in range(1, TOTAL_PAGES + 1):
    out_path = os.path.join(OUT_DIR, f"chapter-8-page-{num}.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(render_page(num))

print(f"Generated {TOTAL_PAGES} pages for Chapter 8 (4 paragraphs per page minimum).")
