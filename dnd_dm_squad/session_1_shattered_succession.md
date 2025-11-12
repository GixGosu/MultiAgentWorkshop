# Session 1: The Shattered Succession
## "Death is Only the Beginning"

---

## Session Overview

**Level:** 1
**Expected Duration:** 3-4 hours
**Key Themes:** First death, discovery of immortality curse, introduction to dream zones
**Major NPCs:** Captain Dovan, Dream Merchant Vex
**Location:** The Crimson Battlefield (dream zone)

---

## Pre-Session: Character Creation Guidance

**Tell your players:**
- Create level 1 characters with standard starting equipment
- Your characters are soldiers, mercenaries, or military academy students
- You were stationed at the Grand Military Academy when things went wrong
- Don't worry too much about backstory—what happens in Session 1 will define you
- Be prepared for things to get weird

**Don't tell them:**
- They will die in this session
- They will resurrect
- The world is dream-warped

---

## Agent Orchestration: Opening Scene

### ORCHESTRATOR OUTPUT

```json
{
  "mode": "explore",
  "narrative_goal": [
    "Introduce the dream-warped Crimson Battlefield",
    "Establish the horror of endless war",
    "Guide players toward survival and escape"
  ],
  "focus_npcs": ["Captain Dovan", "Dream Merchant Vex"],
  "location": "crimson_battlefield_edge",
  "stakes": "Immediate survival in hostile dream zone; discovering what happened to the academy"
}
```

### LORE & CONTINUITY OUTPUT

```json
{
  "location_detail": "The Grand Military Academy where you trained has been transformed into a nightmare. The parade grounds are now churned mud mixed with blood that never dries. Spectral soldiers in armor from a dozen different eras clash endlessly, their screams echoing across a sky the color of a fresh wound. The air tastes of copper and smoke. Your barracks, once orderly stone buildings, now lean at impossible angles, half-sunk into ground that pulses like living flesh.",
  "npc_briefs": [
    {
      "name": "Captain Dovan",
      "role": "Your training officer, cursed immortal (7 deaths)",
      "current_intent": "Trying to maintain order and lead survivors out of the dream zone despite his iron-skin corruption affecting his judgment"
    },
    {
      "name": "Dream Merchant Vex",
      "role": "Mysterious figure who appears in dream zones",
      "current_intent": "Observing the newly cursed, possibly offering cryptic guidance or items for a price"
    }
  ],
  "relevant_history": [
    "You were sleeping in your barracks three days ago when the transformation began",
    "The Emperor Valdros died seven days ago—this is known across the realm",
    "The academy has been cut off from the outside world since the change",
    "Many students and officers have gone missing or been killed by the spectral armies"
  ],
  "secret_hooks": [
    "Captain Dovan knows more about the curse than he's saying—he's died 7 times already",
    "Vex is collecting the newly cursed for an unknown purpose",
    "The dream zone is a manifestation of Valdros's guilt over a specific historical battle",
    "One of the spectral generals is actually still alive and trapped in the loop"
  ]
}
```

### RULES & ENCOUNTERS OUTPUT

```json
{
  "checks": [
    {
      "who": "group",
      "skill_or_save": "Perception",
      "dc": 13,
      "reason": "Notice Captain Dovan's iron-corrupted skin and realize he's changed"
    },
    {
      "who": "any party member",
      "skill_or_save": "History",
      "dc": 15,
      "reason": "Recognize the spectral armies are reenacting the Battle of Crimson Fields from 800 years ago"
    },
    {
      "who": "group",
      "skill_or_save": "Survival",
      "dc": 14,
      "reason": "Navigate through the battlefield safely without drawing spectral attention"
    }
  ],
  "base_encounter": {}
}
```

### COMBAT BALANCE OUTPUT

```json
{
  "balanced_encounter": {},
  "difficulty": "none",
  "notes": "Opening scene is exploration and atmosphere. Combat comes later."
}
```

### NARRATOR OUTPUT

The Grand Military Academy where you trained just three days ago has become a waking nightmare. The parade grounds stretch before you, transformed into churned mud mixed with blood that never dries, never soaks into the earth. Spectral soldiers in armor from a dozen different eras—ancient bronze, medieval plate, modern steel—clash endlessly across the field. Their screams echo beneath a sky the color of a fresh wound. The air tastes of copper and smoke, catching in your throat with every breath.

Your barracks, once orderly stone buildings where you slept safely, now lean at impossible angles, half-sunk into ground that pulses rhythmically like living flesh. 

Through the chaos, you spot Captain Dovan—your training officer—waving frantically from the edge of the parade ground. Even at this distance, something seems wrong about him. His uniform is torn, and his exposed skin has a strange, metallic sheen.

You have several options:
- Make your way to Captain Dovan, trying to stay unnoticed - Roll Survival (DC 14) to navigate safely
- Observe the spectral battle from a distance - Roll Perception (DC 13) to notice important details
- Examine Captain Dovan more closely when you reach him - Roll Perception (DC 13) to notice his corruption
- Try to recall what historical battle this might be - Roll History (DC 15)

The spectral armies pay you no attention—for now. But the ground pulses beneath your feet, and somewhere in the distance, something that sounds almost like breathing echoes across the battlefield.

---

## Scene 1: Gathering the Survivors

**Goal:** Establish party unity, introduce Captain Dovan, set up the escape mission

### Agent Orchestration

**ORCHESTRATOR:**
```json
{
  "mode": "social",
  "narrative_goal": [
    "Captain Dovan explains the situation (partially)",
    "Establish the mission: reach the academy's north gate",
    "Players notice Dovan's strange behavior and appearance"
  ],
  "focus_npcs": ["Captain Dovan"],
  "location": "barracks_ruins",
  "stakes": "Getting information and leadership in a crisis"
}
```

**LORE & CONTINUITY:**
```json
{
  "location_detail": "The ruins of your barracks provide minimal shelter. Half the building has sunk into the pulsing ground. Inside, a dozen other survivors huddle—students like yourselves, all wide-eyed and terrified. Captain Dovan stands near a makeshift map scratched into the floor with a sword point. His skin has an unmistakable iron-grey sheen, and when he grips the table, his fingers leave dents in the wood.",
  "npc_briefs": [
    {
      "name": "Captain Dovan",
      "role": "Training officer, secretly cursed immortal",
      "current_intent": "Lead survivors to the north gate, hide his growing corruption, maintain the illusion of control"
    }
  ],
  "relevant_history": [
    "Captain Dovan has always been stern but fair",
    "He served in the Emperor's Legions for twenty years before becoming an instructor",
    "The north gate was the academy's main entrance—if it still exists, it might be a way out"
  ],
  "secret_hooks": [
    "Dovan's iron skin is spreading; he can barely feel his hands anymore",
    "He died his first death trying to save students and has been dying repeatedly ever since",
    "He's terrified the students will turn on him if they realize he's becoming a monster"
  ]
}
```

**RULES & ENCOUNTERS:**
```json
{
  "checks": [
    {
      "who": "any party member",
      "skill_or_save": "Insight",
      "dc": 14,
      "reason": "Realize Captain Dovan is hiding something or is afraid"
    },
    {
      "who": "any party member",
      "skill_or_save": "Medicine or Arcana",
      "dc": 16,
      "reason": "Understand that Dovan's iron skin is unnatural and spreading"
    }
  ],
  "base_encounter": {}
}
```

**NARRATOR:**

Captain Dovan stands over a crude map scratched into the floor, his iron-grey hands leaving dents in the wooden table edge. He doesn't seem to notice. A dozen other survivors—students like yourselves—huddle in the corners of the half-collapsed barracks. The building groans and shifts around you.

"Listen up," Dovan's voice is rougher than you remember, like gravel scraping together. "Whatever happened three days ago, it's still happening. The academy is... wrong. Changed. But the north gate is our best chance of escape. It's half a mile through this chaos."

He points to the map. "We move in groups. Stay quiet. Don't engage the spectral soldiers—they'll ignore you if you don't interfere with their battle. Stick together. Follow my lead."

His hand shakes slightly as he grips his sword. Up close, you can see his skin has a metallic texture, and his eyes have lost some of their warmth—they're harder now, literally and figuratively.

"Any questions? We move in five minutes."

You can:
- Ask Dovan what's wrong with his skin - may require persuasion or careful approach
- Ask about what happened to the academy - he'll share what he knows
- Examine Dovan's condition - Roll Medicine or Arcana (DC 16) to understand the transformation
- Read Dovan's emotional state - Roll Insight (DC 14) to sense his fear and desperation
- Prepare equipment and organize with other students

---

## Scene 2: Through the Crimson Battlefield

**Goal:** First combat encounter, first character deaths (key moment)

### Agent Orchestration

**ORCHESTRATOR:**
```json
{
  "mode": "combat",
  "narrative_goal": [
    "Create desperate combat situation",
    "Ensure at least some PCs die",
    "Establish that death here feels real and terrifying"
  ],
  "focus_npcs": ["Captain Dovan"],
  "location": "crimson_battlefield_center",
  "stakes": "Character lives—though they don't know death isn't permanent yet"
}
```

**LORE & CONTINUITY:**
```json
{
  "location_detail": "You're halfway across the battlefield when the spectral armies suddenly focus on you. The ghostly soldiers stop their eternal reenactment and turn as one. Their hollow eyes fix on your group. The ground beneath you pulses faster, like a heartbeat accelerating. Captain Dovan curses—something has drawn their attention. Whether it's the living intruding on death's domain or something else, you've become part of the battle now.",
  "npc_briefs": [
    {
      "name": "Captain Dovan",
      "role": "Combat leader trying to protect students",
      "current_intent": "Fight to the death to get students across the field; willing to sacrifice himself"
    }
  ],
  "relevant_history": [
    "The Battle of Crimson Fields ended with massive casualties on both sides",
    "No quarter was given; it was a slaughter",
    "Emperor Valdros was a young general then, and this was his first major command"
  ],
  "secret_hooks": [
    "The spectral armies attack anyone who shows fear—Valdros's subconscious punishing cowardice",
    "Dovan will die again here, his eighth death, pushing his corruption further",
    "One spectral general is actually a living person trapped in the loop"
  ]
}
```

**RULES & ENCOUNTERS:**
```json
{
  "checks": [],
  "base_encounter": {
    "enemies": [
      {
        "name": "Spectral Soldier",
        "role": "striker",
        "base_hp": 15,
        "base_ac": 14,
        "base_attack_bonus": 4
      },
      {
        "name": "Spectral Soldier",
        "role": "striker",
        "base_hp": 15,
        "base_ac": 14,
        "base_attack_bonus": 4
      },
      {
        "name": "Spectral Soldier",
        "role": "striker",
        "base_hp": 15,
        "base_ac": 14,
        "base_attack_bonus": 4
      },
      {
        "name": "Spectral Lieutenant",
        "role": "controller",
        "base_hp": 25,
        "base_ac": 16,
        "base_attack_bonus": 5
      }
    ],
    "terrain": "Blood-mud difficult terrain (costs extra movement), spectral armies on all sides provide visual chaos, pulsing ground requires concentration saves for spells",
    "objectives": "Reach the far side of the battlefield (100 feet away) or defeat all spectral enemies; fleeing is possible but difficult"
  }
}
```

**COMBAT BALANCE:**
```json
{
  "balanced_encounter": {
    "enemies": [
      {
        "name": "Spectral Soldier",
        "role": "striker",
        "hp": 18,
        "ac": 14,
        "attack_bonus": 4,
        "special_notes": "Cold-forged longsword does 1d8+2 slashing plus 1d4 cold damage. Vulnerable to radiant damage."
      },
      {
        "name": "Spectral Soldier",
        "role": "striker",
        "hp": 18,
        "ac": 14,
        "attack_bonus": 4,
        "special_notes": "Cold-forged longsword does 1d8+2 slashing plus 1d4 cold damage. Vulnerable to radiant damage."
      },
      {
        "name": "Spectral Soldier",
        "role": "striker",
        "hp": 18,
        "ac": 14,
        "attack_bonus": 4,
        "special_notes": "Cold-forged longsword does 1d8+2 slashing plus 1d4 cold damage. Vulnerable to radiant damage."
      },
      {
        "name": "Spectral Lieutenant",
        "role": "controller",
        "hp": 28,
        "ac": 16,
        "attack_bonus": 5,
        "special_notes": "Cold-forged longsword does 1d8+3 slashing plus 1d6 cold damage. Can command soldiers to attack specific targets. Resistant to non-magical damage."
      }
    ],
    "terrain": "Blood-mud is difficult terrain. Pulsing ground requires DC 12 CON save to maintain concentration on spells. Spectral armies provide half-cover if positioned correctly.",
    "objectives": "Survive and reach the far side (100 feet), or defeat all enemies. Players can flee but must succeed on Athletics or Acrobatics checks.",
    "escape_options": "Run for it (DC 13 Athletics or Acrobatics to avoid opportunity attacks), hide among spectral armies (DC 15 Stealth), or Captain Dovan can sacrifice himself to buy time"
  },
  "difficulty": "deadly",
  "notes": "This is intentionally lethal for level 1 characters. Expect 2-3 PC deaths. This is the designed experience—their first deaths introduce the immortality curse. Captain Dovan will die his 8th death protecting students, showing PCs they're not alone in being cursed."
}
```

**NARRATOR:**

You're halfway across the battlefield, boots squelching in the blood-mud, when every spectral soldier stops mid-swing. Silence crashes across the field like a physical force. Then, as one, thousands of hollow eyes turn toward your small group.

The nearest spectral soldiers break from their eternal battle and advance. Three soldiers in ancient bronze armor raise cold-forged swords. Behind them, a lieutenant in black plate armor points directly at you, and you hear his voice—impossible, he's a ghost—commanding: "No living witness to Crimson Fields. Kill them."

Captain Dovan steps forward, his iron-grey skin gleaming. "RUN!" he roars. "Get to the gate! I'll hold them!"

Initiative! Roll for combat.

**Combat Setup:**
- PCs start 100 feet from the far edge of the battlefield (safety)
- 3 Spectral Soldiers engage immediately (melee range)
- 1 Spectral Lieutenant hangs back (30 feet), directing them
- Captain Dovan engages 2 soldiers to give PCs advantage
- Blood-mud is difficult terrain (double movement cost)
- Every spell requires DC 12 CON save to maintain concentration due to pulsing ground

**Tactical Notes for DM:**
- Play this deadly—hit hard, target low-AC characters
- If a PC drops to 0 HP, describe death vividly (spectral blade through chest, cold spreading from wound, darkness)
- Have Dovan fall dramatically around round 3-4, buying time with his life
- At least 2 PCs should die here—this is narratively essential
- Survivors can flee or fight to the end

**If PCs are winning too easily:** More spectral soldiers arrive. The dream wants blood.

**If TPK occurs:** Perfect. Continue to Scene 3.

---

## Scene 3: The First Resurrection

**Goal:** Reveal the immortality curse, create horror and confusion

### Agent Orchestration

**ORCHESTRATOR:**
```json
{
  "mode": "explore",
  "narrative_goal": [
    "PCs wake up after death",
    "Introduce first signs of corruption",
    "Meet Dream Merchant Vex who explains (partially)"
  ],
  "focus_npcs": ["Dream Merchant Vex", "Captain Dovan"],
  "location": "resurrection_site",
  "stakes": "Understanding what has happened; dealing with the reality of undeath/immortality"
}
```

**LORE & CONTINUITY:**
```json
{
  "location_detail": "You wake in darkness, lying on cold stone. Slowly, awareness returns. You're in the ruins of the academy's chapel, though the walls are covered in pulsing veins of crimson light. The wounds that killed you are gone—completely healed, not even scars remain. But something feels different. Wrong. You can see your own hands glowing faintly in the darkness, and there's a strange taste in your mouth, like copper and ash.",
  "npc_briefs": [
    {
      "name": "Dream Merchant Vex",
      "role": "Mysterious dream zone merchant",
      "current_intent": "Explain the basics of the curse, offer cryptic guidance, possibly sell information or items"
    },
    {
      "name": "Captain Dovan",
      "role": "Fellow cursed immortal",
      "current_intent": "Wake up from his 8th death with worsening corruption, help PCs understand what they've become"
    }
  ],
  "relevant_history": [
    "You died. You remember it vividly. The cold, the darkness, the certainty of death.",
    "Hours have passed—the chapel shows it's now night",
    "Other dead students haven't returned; only you and Dovan are here"
  ],
  "secret_hooks": [
    "Vex knows exactly what the curse is and has seen it before",
    "Not everyone resurrects—only the 'chosen' (criteria unknown)",
    "Each PC should notice subtle changes: eye color shift, voice different, odd cravings"
  ]
}
```

**RULES & ENCOUNTERS:**
```json
{
  "checks": [
    {
      "who": "each PC individually",
      "skill_or_save": "Perception",
      "dc": 10,
      "reason": "Notice your own corruption signs (eyes glowing, skin texture changed, etc.)"
    },
    {
      "who": "any party member",
      "skill_or_save": "Insight",
      "dc": 15,
      "reason": "Realize Vex knows far more than he's saying and has an agenda"
    },
    {
      "who": "any party member",
      "skill_or_save": "Arcana or Religion",
      "dc": 16,
      "reason": "Understand this isn't normal resurrection—something fundamental has changed"
    }
  ],
  "base_encounter": {}
}
```

**NARRATOR:**

Darkness. Cold. Then... breath.

You gasp and jolt upright, hands flying to where the spectral blade pierced your chest. Nothing. No wound, no blood, not even a scar. Your armor and clothes are whole, as if death never happened. But you remember it—the cold spreading from the wound, the darkness closing in, the certainty that it was over.

You're in the ruins of the academy chapel. Faint crimson light pulses through veins that crawl across the stone walls like living things. Around you, your companions who fell in battle are stirring, waking with the same confusion and horror you feel.

And you're not alone.

A figure sits on the broken altar, draped in a patchwork coat that seems to shift colors in the pulsing light. They're androgynous, ageless, with eyes like polished coins that reflect more light than they should. A small table has been set up beside them, covered in strange objects: bottles of glowing liquid, crystals that hum, a mirror that shows a sky you've never seen.

"Ah," the figure says pleasantly. "The newly awakened. How does eternity feel?"

Near the chapel entrance, Captain Dovan groans and sits up. His skin is darker iron now, spreading up his neck. He stares at his hands with undisguised horror.

The figure on the altar smiles. "I am Vex. Welcome to your new existence, little immortals. I imagine you have questions. I have some answers—for the right price."

You can:
- Examine yourself for changes - Roll Perception (DC 10) to notice your corruption
- Demand answers from Vex about what happened
- Check on Captain Dovan and compare experiences
- Try to understand the nature of this curse - Roll Arcana or Religion (DC 16)
- Assess if Vex is trustworthy - Roll Insight (DC 15)
- Attempt to leave the chapel and find the north gate

Your bodies feel different. Strong, but wrong. And somewhere deep inside, you know with absolute certainty: you cannot die. Not really. Not anymore.

**DM Notes:**
- Give each PC a specific corruption sign:
  - Eyes now glow faintly (gold, silver, red, green—player's choice)
  - Voice has a slight echo or harmonic quality
  - Skin feels colder/warmer to the touch
  - Food tastes like ash (but you don't need to eat)
  - Shadows move wrong around you
- Vex will answer 3 questions truthfully, then demand payment (gold, a memory, a promise, etc.) for more
- Dovan is devastated by his 8th death; his iron corruption is visible to everyone now
- This scene is for processing and information gathering

**What Vex knows and will share:**
1. "You're cursed with immortality. Death returns you, changed."
2. "The Emperor's death broke something in reality. The dreams manifested. The curse spread."
3. "Each death corrupts you. Slowly you'll become... something else."
4. "The academy is trapped in a dream zone. But the north gate still exists, at the edge."
5. "Not everyone gets the curse. You're special. Lucky. Or damned. Depends on perspective."

---

## Scene 4: Escape to Reality

**Goal:** Guide players to edge of dream zone, introduce the wider world, set up next session

### Agent Orchestration

**ORCHESTRATOR:**
```json
{
  "mode": "explore",
  "narrative_goal": [
    "Navigate to the north gate with new information",
    "Exit the dream zone",
    "See the state of the wider world"
  ],
  "focus_npcs": ["Captain Dovan"],
  "location": "north_gate_transition",
  "stakes": "Leaving the nightmare behind, facing an uncertain future"
}
```

**LORE & CONTINUITY:**
```json
{
  "location_detail": "The north gate stands at the boundary between nightmare and reality. On one side, the Crimson Battlefield pulses with spectral war. On the other, normal countryside—but even that looks wrong. The sky has strange colors at the horizon. Distant cities show lights that flicker oddly. The world beyond is changed too, just not as dramatically. Captain Dovan stands at the threshold, iron skin gleaming, staring out at a realm he no longer fully understands.",
  "npc_briefs": [
    {
      "name": "Captain Dovan",
      "role": "Mentor figure, fellow cursed",
      "current_intent": "Leave the academy behind, warn the PCs about the wider chaos, part ways or stay together"
    }
  ],
  "relevant_history": [
    "The Emperor died seven days ago",
    "Dream zones have appeared across the realm",
    "The seven factions are fighting for succession",
    "You are now cursed immortals, marked and changed"
  ],
  "secret_hooks": [
    "Dovan will seek out General Cassian's faction—military order appeals to him",
    "Agents of multiple factions are watching for cursed immortals leaving dream zones",
    "The PCs are being tracked by someone—Vex sent word ahead",
    "A faction war skirmish is happening nearby"
  ]
}
```

**RULES & ENCOUNTERS:**
```json
{
  "checks": [
    {
      "who": "group",
      "skill_or_save": "Perception",
      "dc": 14,
      "reason": "Notice that the 'normal' world outside the gate is also subtly wrong"
    },
    {
      "who": "any party member",
      "skill_or_save": "Insight",
      "dc": 13,
      "reason": "Realize Dovan is about to leave and go his own way unless convinced otherwise"
    }
  ],
  "base_encounter": {}
}
```

**NARRATOR:**

The north gate stands before you, exactly where it always was—a simple stone arch marking the academy's main entrance. But now it's a threshold between worlds. Behind you, the Crimson Battlefield pulses with endless war, the sky bleeding crimson, the ground alive with nightmare. 

Ahead, through the arch, you see normal countryside: grass, trees, a road leading away. But even that normalcy feels fragile. The sky has strange colors at the horizon—streaks of purple and green that shouldn't be there. Distant lights flicker in patterns that hurt to watch. The world beyond the dream zone is changed too, just not as dramatically.

Captain Dovan stands at the threshold, one boot in nightmare, one in reality. His iron skin gleams in the strange light. He turns to you, his harder eyes meeting yours.

"This is where I leave you," he says, voice like grinding metal. "I'm heading for the capital. General Cassian's forces are still organized, still holding order. I'm a soldier. That's all I know how to be, even if I'm becoming a monster."

He pauses, looking at his iron hands. "You're cursed like me now. Each death will change you. Count them. Remember who you were. It gets harder."

He looks up at the group. "The realm is in chaos. Seven factions fighting for the throne. Dream zones spreading. And immortals like us? We're going to be hunted, recruited, worshipped, or destroyed depending on who finds us first."

He steps fully through the gate, into reality. "Choose your path carefully. And try not to die too often."

Then he's walking away down the road, toward whatever future awaits.

You stand at the gate between nightmare and reality, newly immortal, corrupted by your first deaths, and facing a world in chaos.

**What do you do?**

---

## Session End: Questions and Hooks

End the session with these questions for the players:

1. **Where do you go?** The capital? A city? Seek out one of the Seven factions? Try to find answers about the curse?

2. **How do you feel about your immortality?** Gift? Curse? Horrifying?

3. **What did you think of Captain Dovan's choice?** Follow him? Go your own way?

4. **Did anyone notice their corruption?** How does it make you feel?

5. **What do you want to investigate next?** The curse? The factions? The dream zones? The Emperor's death?

### Hooks for Session 2:

- **Faction Recruitment:** Agents of one or more factions approach the PCs, having heard about "immortals emerging from the Crimson Battlefield"

- **Another Cursed:** They meet another cursed immortal with more deaths/corruption who serves as a warning or mentor

- **Dream Zone Investigation:** A faction hires them to explore another dream zone and retrieve something valuable

- **The Shadowborn's Interest:** A mysterious message arrives: "We know what you are. We can help. Come alone."

- **Dovan in Danger:** Word reaches them that Captain Dovan has been captured by revolutionaries who want to execute immortals publicly

---

## DM Notes & Guidance

### Key Session 1 Objectives:
✓ Introduce the dream-warped world
✓ Kill PCs and reveal immortality curse
✓ Show first corruption signs
✓ Introduce Captain Dovan as fellow cursed
✓ Meet Vex and learn basic curse mechanics
✓ Hint at the Seven factions
✓ End with agency—players choose their path

### Pacing Recommendations:
- **Opening Scene (30 min):** Atmosphere, exploration, reaching Dovan
- **Scene 1 (20 min):** Dovan briefing, character interactions
- **Scene 2 (45-60 min):** COMBAT - play it deadly, dramatic deaths
- **Scene 3 (40 min):** Resurrection, Vex, information gathering, processing
- **Scene 4 (20 min):** Escape, Dovan's departure, setting up future
- **Wrap-up (10 min):** Questions, hooks, scheduling Session 2

### Important Reminders:
- **Deaths should be dramatic and memorable** - describe them vividly
- **Corruption should feel personal** - tailor it to each character
- **Don't explain everything** - mystery drives engagement
- **Let players drive investigation** - they'll have many questions
- **Emphasize choice** - multiple factions, multiple paths forward
- **The tone is dark but not hopeless** - they're powerful, just cursed

### Adjustments for Your Table:
- **Less lethal table?** Have only 1-2 PCs die, others witness it
- **More roleplay-focused?** Expand Scene 3 with Vex, add moral questions
- **Combat-heavy players?** Add a second combat encounter before the gate
- **Investigation-focused?** Add more environmental clues about Valdros and the battle

### Post-Session:
- Have players track their **death count** and **corruption signs**
- Establish which faction(s) interest them most
- Note any NPCs they particularly liked or hated
- Prepare hooks based on their stated interests
- Begin plotting which successor faction to introduce next

---

## Corruption Track (Start of Campaign)

Track this for each PC:

| PC Name | Deaths | Corruption Signs | Notes |
|---------|--------|------------------|-------|
| | 1 | Eyes glow faintly [color] | From Session 1 |
| | 1 | Voice has echo quality | From Session 1 |
| | 1 | Skin temperature changed | From Session 1 |
| | 1 | Food tastes like ash | From Session 1 |

At **2 deaths**, add mechanical changes (minor stat adjustments, resistances, or flaws).

---

## Props & Handouts (Optional)

- **Valdros Death Announcement:** A proclamation declaring the Emperor dead
- **Faction Propaganda:** Flyers or notices from different factions recruiting
- **Corruption Mirror:** A description card for each PC's corruption signs
- **Dream Zone Map:** Sketchy map showing known dream zones across the realm
- **Vex's Business Card:** A strange card that changes text when you look away

---

**End of Session 1 Plan**

This session introduces all three pillars (Immortal Corruption, Factional War, Dream-Warped Reality), creates immediate investment through death and resurrection, and launches the PCs into the wider campaign with agency and choices.

The horror of dying, the strange gift of returning, and the terrible price of corruption should all be established. Now the players must decide: who will they support in the succession war? How far will they go? And how many deaths can they afford?

**Next Session Prep:**
- Based on player choices, prepare detailed faction introduction
- Design next dream zone if they choose exploration
- Develop rival cursed immortal NPC
- Plan first major moral choice involving corruption
