/* ============================================================
   Axom Space Map — the solar system, in numbers
   ------------------------------------------------------------
   Every figure below is the mean value printed in the English
   Wikipedia article for that body (checked December 2026), which
   follows the NASA planetary fact sheet. Moon counts are the totals
   known at that date. orbitR / radius are drawing units, not scale:
   the real distances would put Neptune 7,000 sun-widths away, so the
   circles are compressed the way every textbook diagram compresses
   them. The caption under the map says so.
   ============================================================ */
"use strict";

window.SPACE = {
  bodies: [
    {
      id: "sun",
      kind: "star",
      radius: 2.6,
      orbitR: 0,
      periodDays: 0,
      color: "#ffcf5c",
      color2: "#f97316",
      name: { en: "Sun", as: "সূৰ্য্য" },
      tag: { en: "The only star of the solar system", as: "সৌৰজগতৰ একমাত্ৰ তৰা" },
      facts: {
        en: {
          type: "Star (G-type main sequence)",
          distance: "Centre of the solar system",
          diameter: "13,91,400 km",
          year: "One orbit of the Milky Way: 225-250 million years",
          day: "About 25 days at the equator, 34 at the poles",
          moons: "8 planets and 5 dwarf planets orbit it",
          temp: "Surface 5,500 °C, core 1.57 crore °C"
        },
        as: {
          type: "তৰা (G-শ্ৰেণীৰ মূল পৰ্যায়)",
          distance: "সৌৰজগতৰ কেন্দ্ৰ",
          diameter: "13,91,400 km",
          year: "আকাশগংগা পৰিভ্ৰমণ: 22.5-25 কোটি বছৰ",
          day: "বিষুৱ ৰেখাত প্ৰায় 25 দিন, মেৰুত 34 দিন",
          moons: "8 টা গ্ৰহ আৰু 5 টা বামন গ্ৰহ ইয়াৰ চাৰিওফালে ঘূৰে",
          temp: "পৃষ্ঠ 5,500 °C, কেন্দ্ৰ 1.57 কোটি °C"
        }
      },
      examPoint: {
        en: "The Sun holds 99.86% of the mass of the solar system. Its light takes 8 minutes 20 seconds to reach the Earth, and it is the only star in the system.",
        as: "সৌৰজগতৰ 99.86% ভৰ সূৰ্য্যৰ মাজত। সূৰ্য্যৰ পোহৰে পৃথিৱীত পাবলৈ 8 মিনিট 20 ছেকেণ্ড লয়, আৰু সৌৰজগতৰ একমাত্ৰ তৰা ইয়েই।"
      }
    },
    {
      id: "mercury",
      kind: "planet",
      radius: 0.5,
      orbitR: 7.6,
      periodDays: 88,
      color: "#b9b4ab",
      color2: "#6b6660",
      name: { en: "Mercury", as: "বুধ" },
      tag: { en: "Nearest and smallest planet", as: "সূৰ্য্যৰ আটাইতকৈ ওচৰৰ সৰু গ্ৰহ" },
      facts: {
        en: {
          type: "Terrestrial (rocky) planet",
          distance: "5.79 crore km (0.39 AU)",
          diameter: "4,879 km",
          year: "88 Earth days",
          day: "58.6 Earth days",
          moons: "0",
          temp: "-173 °C to 427 °C"
        },
        as: {
          type: "শিলাময় (পাৰ্থিৱ) গ্ৰহ",
          distance: "5.79 কোটি km (0.39 AU)",
          diameter: "4,879 km",
          year: "88 দিন",
          day: "58.6 দিন",
          moons: "0",
          temp: "-173 °C ৰ পৰা 427 °C"
        }
      },
      examPoint: {
        en: "Mercury is the fastest planet — one revolution in 88 days — and the smallest. With almost no atmosphere the day side bakes at 427 °C while the night side falls to -173 °C.",
        as: "বুধ আটাইতকৈ দ্ৰুতগামী গ্ৰহ — 88 দিনত এটা পৰিভ্ৰমণ — আৰু আটাইতকৈ সৰু। বায়ুমণ্ডল প্ৰায় নথকাৰ বাবে দিনৰ ভাগত 427 °C আৰু ৰাতি -173 °C হয়।"
      }
    },
    {
      id: "venus",
      kind: "planet",
      radius: 0.62,
      orbitR: 11.0,
      periodDays: 224.7,
      color: "#f6d9a0",
      color2: "#b07d3c",
      name: { en: "Venus", as: "শুক্ৰ" },
      tag: { en: "Hottest planet", as: "আটাইতকৈ উষ্ণ গ্ৰহ" },
      facts: {
        en: {
          type: "Terrestrial (rocky) planet",
          distance: "10.82 crore km (0.72 AU)",
          diameter: "12,104 km",
          year: "224.7 Earth days",
          day: "243 Earth days, backwards",
          moons: "0",
          temp: "About 464 °C"
        },
        as: {
          type: "শিলাময় (পাৰ্থিৱ) গ্ৰহ",
          distance: "10.82 কোটি km (0.72 AU)",
          diameter: "12,104 km",
          year: "224.7 দিন",
          day: "243 দিন, ওলোটা দিশত",
          moons: "0",
          temp: "প্ৰায় 464 °C"
        }
      },
      examPoint: {
        en: "Venus is the hottest planet, not Mercury: its thick carbon-dioxide atmosphere traps heat and keeps the surface at about 464 °C. It spins east to west, so the Sun rises in the west there, and it appears as the morning star or the evening star.",
        as: "আটাইতকৈ উষ্ণ গ্ৰহ শুক্ৰ, বুধ নহয়: ইয়াৰ ঘন কাৰ্বন ডাই-অক্সাইড বায়ুমণ্ডলে তাপ ধৰি ৰাখি পৃষ্ঠৰ উষ্ণতা প্ৰায় 464 °C ৰাখে। ই পূৱৰ পৰা পশ্চিমলৈ ঘূৰে, গতিকে তাত সূৰ্য্য পশ্চিমে উদয় হয়; ই ৰাতিপুৱা বা গধূলিৰ তৰা হিচাপে দেখা দিয়ে।"
      }
    },
    {
      id: "earth",
      kind: "planet",
      radius: 0.66,
      orbitR: 14.6,
      periodDays: 365.25,
      color: "#6fb7f0",
      color2: "#1d4ed8",
      name: { en: "Earth", as: "পৃথিৱী" },
      tag: { en: "The blue planet", as: "নীলা গ্ৰহ" },
      facts: {
        en: {
          type: "Terrestrial (rocky) planet",
          distance: "14.96 crore km (1 AU)",
          diameter: "12,742 km",
          year: "365.25 days",
          day: "23 hours 56 minutes",
          moons: "1 (the Moon)",
          temp: "Average 15 °C"
        },
        as: {
          type: "শিলাময় (পাৰ্থিৱ) গ্ৰহ",
          distance: "14.96 কোটি km (1 AU)",
          diameter: "12,742 km",
          year: "365.25 দিন",
          day: "23 ঘণ্টা 56 মিনিট",
          moons: "1 (চন্দ্ৰ)",
          temp: "গড় 15 °C"
        }
      },
      examPoint: {
        en: "Earth is the only planet known to support life, the fifth largest, and the only one with liquid water on its surface. Its 23.5° tilt gives the seasons; the extra 0.25 day is why a leap year comes every four years.",
        as: "পৃথিৱী জীৱন থকা বুলি জনা একমাত্ৰ গ্ৰহ, আকাৰত পঞ্চম আৰু পৃষ্ঠত জল থকা একমাত্ৰ গ্ৰহ। 23.5° ঢালৰ বাবে ঋতু হয়; 0.25 অতিৰিক্ত দিনৰ বাবেই প্ৰতি চাৰি বছৰত এটা অধিবৰ্ষ পৰে।"
      }
    },
    {
      id: "moon",
      kind: "moon",
      radius: 0.2,
      orbitR: 1.15,
      periodDays: 27.3,
      color: "#d8d8d8",
      color2: "#7c7c7c",
      name: { en: "Moon", as: "চন্দ্ৰ" },
      tag: { en: "Earth's only natural satellite", as: "পৃথিৱীৰ একমাত্ৰ প্ৰাকৃতিক উপগ্ৰহ" },
      facts: {
        en: {
          type: "Natural satellite of the Earth",
          distance: "3,84,400 km from the Earth",
          diameter: "3,474 km",
          year: "27.3 days around the Earth",
          day: "27.3 days (tidally locked)",
          moons: "—",
          temp: "-179 °C to 119 °C"
        },
        as: {
          type: "পৃথিৱীৰ প্ৰাকৃতিক উপগ্ৰহ",
          distance: "পৃথিৱীৰ পৰা 3,84,400 km",
          diameter: "3,474 km",
          year: "পৃথিৱীক 27.3 দিনত এপাক",
          day: "27.3 দিন (একেই ফালে মুখ কৰি)",
          moons: "—",
          temp: "-179 °C ৰ পৰা 119 °C"
        }
      },
      examPoint: {
        en: "The Moon always keeps the same face towards the Earth because its rotation and revolution take the same 27.3 days. Neil Armstrong and Edwin Aldrin landed there on 20 July 1969 in Apollo 11.",
        as: "চন্দ্ৰৰ ঘূৰ্ণন আৰু পৰিভ্ৰমণৰ সময় একে — 27.3 দিন — গতিকে ই সদায় একেই ফালে পৃথিৱীলৈ মুখ কৰি থাকে। 1969 চনৰ 20 জুলাইত Apollo 11 ত নীল আৰ্মষ্ট্ৰঙ আৰু এডউইন অলড্ৰিনে তাত অৱতৰণ কৰে।"
      }
    },
    {
      id: "mars",
      kind: "planet",
      radius: 0.55,
      orbitR: 18.4,
      periodDays: 687,
      color: "#e2764f",
      color2: "#9b3418",
      name: { en: "Mars", as: "মংগল" },
      tag: { en: "The red planet", as: "ৰঙা গ্ৰহ" },
      facts: {
        en: {
          type: "Terrestrial (rocky) planet",
          distance: "22.79 crore km (1.52 AU)",
          diameter: "6,779 km",
          year: "687 Earth days",
          day: "24 hours 37 minutes",
          moons: "2 (Phobos, Deimos)",
          temp: "-110 °C to 35 °C"
        },
        as: {
          type: "শিলাময় (পাৰ্থিৱ) গ্ৰহ",
          distance: "22.79 কোটি km (1.52 AU)",
          diameter: "6,779 km",
          year: "687 দিন",
          day: "24 ঘণ্টা 37 মিনিট",
          moons: "2 (ফ'বছ, ডিমছ)",
          temp: "-110 °C ৰ পৰা 35 °C"
        }
      },
      examPoint: {
        en: "Mars looks red because of iron oxide in its soil. It carries Olympus Mons, the largest volcano in the solar system, and its two moons are Phobos and Deimos.",
        as: "মংগলৰ মাটিত থকা আয়ৰন অক্সাইডৰ বাবে ই ৰঙা দেখা যায়। ইয়াত সৌৰজগতৰ আটাইতকৈ ডাঙৰ আগ্নেয়গিৰি অলিম্পাছ মন্স আছে, আৰু দুই উপগ্ৰহ ফ'বছ আৰু ডিমছ।"
      }
    },
    {
      id: "jupiter",
      kind: "planet",
      radius: 1.55,
      orbitR: 26.6,
      periodDays: 4332.6,
      color: "#e8c39e",
      color2: "#a1663a",
      ring: { color: "#c2ae95", tilt: 0.05, thickness: 0.012, bands: [[1.4, 1.81, 0.16]] },
      name: { en: "Jupiter", as: "বৃহস্পতি" },
      tag: { en: "Largest planet", as: "আটাইতকৈ ডাঙৰ গ্ৰহ" },
      facts: {
        en: {
          type: "Gas giant",
          distance: "77.85 crore km (5.2 AU)",
          diameter: "1,39,772 km",
          year: "11.86 Earth years",
          day: "9 hours 56 minutes (fastest)",
          moons: "115 known (2026)",
          temp: "About -108 °C at 1 bar, -145 °C higher up"
        },
        as: {
          type: "গেছীয় দানৱ গ্ৰহ",
          distance: "77.85 কোটি km (5.2 AU)",
          diameter: "1,39,772 km",
          year: "11.86 বছৰ",
          day: "9 ঘণ্টা 56 মিনিট (আটাইতকৈ দ্ৰুত)",
          moons: "115 টা (2026 লৈ)",
          temp: "1 bar স্তৰত প্ৰায় -108 °C, ওপৰত -145 °C"
        }
      },
      examPoint: {
        en: "Jupiter is the largest planet and spins fastest — one day in under 10 hours. Its Great Red Spot is a storm about 1.3 times the width of the Earth, and Ganymede is the largest moon in the solar system. It also has a faint dust ring.",
        as: "বৃহস্পতি আটাইতকৈ ডাঙৰ গ্ৰহ আৰু আটাইতকৈ দ্ৰুত ঘূৰে — এদিন 10 ঘণ্টাতকৈ কম। ইয়াৰ গ্ৰেট ৰেড স্পট পৃথিৱীৰ ব্যাসৰ প্ৰায় 1.3 গুণ বহল ধুমুহা, আৰু গেনিমিড সৌৰজগতৰ আটাইতকৈ ডাঙৰ উপগ্ৰহ। ইয়াৰো এটা ম্লান ধূলিৰ বলয় আছে।"
      }
    },
    {
      id: "saturn",
      kind: "planet",
      radius: 1.32,
      orbitR: 33.2,
      periodDays: 10759,
      color: "#f0dcae",
      color2: "#ab8451",
      ring: {
        color: "#e9d8ad",
        tilt: 0.2,
        thickness: 0.014,
        bands: [
          [1.11, 1.24, 0.12, "#8f8474"],
          [1.24, 1.53, 0.3, "#c2ae90"],
          [1.53, 1.95, 0.92, "#f7ecd2"],
          [1.95, 2.03, 0.2, "#6d6455"],
          [2.03, 2.27, 0.6, "#e8d8b6"],
          [2.32, 2.36, 0.16, "#d6c8a8"]
        ]
      },
      name: { en: "Saturn", as: "শনি" },
      tag: { en: "The ringed planet", as: "বলয়যুক্ত গ্ৰহ" },
      facts: {
        en: {
          type: "Gas giant",
          distance: "143.4 crore km (9.6 AU)",
          diameter: "1,16,464 km",
          year: "29.45 Earth years",
          day: "10 hours 34 minutes",
          moons: "293 known (2026)",
          temp: "About -139 °C at 1 bar"
        },
        as: {
          type: "গেছীয় দানৱ গ্ৰহ",
          distance: "143.4 কোটি km (9.6 AU)",
          diameter: "1,16,464 km",
          year: "29.45 বছৰ",
          day: "10 ঘণ্টা 34 মিনিট",
          moons: "293 টা (2026 লৈ)",
          temp: "1 bar স্তৰত প্ৰায় -139 °C"
        }
      },
      examPoint: {
        en: "Saturn is the least dense planet — lighter than water — and its rings are made of ice and rock. It has the most known moons, 293, and Titan is the only moon with a substantial atmosphere.",
        as: "শনি আটাইতকৈ কম ঘনত্বৰ গ্ৰহ — পানীতকৈও পাতল — আৰু ইয়াৰ বলয় বৰফ আৰু শিলেৰে গঠিত। আটাইতকৈ বেছি জনা উপগ্ৰহ (293) ইয়াৰ, আৰু টাইটান যথেষ্ট বায়ুমণ্ডল থকা একমাত্ৰ উপগ্ৰহ।"
      }
    },
    {
      id: "uranus",
      kind: "planet",
      radius: 1.0,
      orbitR: 39.8,
      periodDays: 30688.5,
      color: "#a9e7ea",
      color2: "#2c8f96",
      ring: {
        color: "#cfe9ec",
        tilt: 1.45,
        thickness: 0.012,
        bands: [
          [1.64, 1.68, 0.5],
          [1.86, 1.9, 0.4],
          [1.98, 2.02, 0.55]
        ]
      },
      name: { en: "Uranus", as: "ইউৰেনাছ" },
      tag: { en: "The planet on its side", as: "কাষলতিত ঘূৰা গ্ৰহ" },
      facts: {
        en: {
          type: "Ice giant",
          distance: "287.1 crore km (19.2 AU)",
          diameter: "50,724 km",
          year: "84 Earth years",
          day: "17 hours 14 minutes, backwards",
          moons: "29 known (2026)",
          temp: "About -197 °C at 1 bar, -224 °C at the coldest"
        },
        as: {
          type: "বৰফীয় দানৱ গ্ৰহ",
          distance: "287.1 কোটি km (19.2 AU)",
          diameter: "50,724 km",
          year: "84 বছৰ",
          day: "17 ঘণ্টা 14 মিনিট, ওলোটা দিশত",
          moons: "29 টা (2026 লৈ)",
          temp: "1 bar স্তৰত প্ৰায় -197 °C, আটাইতকৈ ঠাণ্ডাত -224 °C"
        }
      },
      examPoint: {
        en: "Uranus is tilted about 98°, so it rolls along its orbit like a ball, and it has the coldest planetary atmosphere — down to -224 °C. William Herschel discovered it in 1781 with a telescope, the first planet found that way.",
        as: "ইউৰেনাছ প্ৰায় 98° ঢাল হৈ আছে, গতিকে ই বলৰ দৰে কক্ষপথত গুটিয়াই যায়, আৰু ইয়াৰ বায়ুমণ্ডল আটাইতকৈ ঠাণ্ডা — -224 °C লৈকে। 1781 চনত উইলিয়াম হাৰ্ছেলে দূৰবীক্ষণেৰে ইয়াক আৱিষ্কাৰ কৰে — এনে উপায়েৰে পোৱা প্ৰথম গ্ৰহ।"
      }
    },
    {
      id: "neptune",
      kind: "planet",
      radius: 0.96,
      orbitR: 46.0,
      periodDays: 60182,
      color: "#7aa5f2",
      color2: "#1e3f9e",
      ring: { color: "#a9c2f0", tilt: 0.3, thickness: 0.012, bands: [[1.7, 1.76, 0.34], [2.1, 2.16, 0.24]] },
      name: { en: "Neptune", as: "নেপচুন" },
      tag: { en: "Farthest planet", as: "আটাইতকৈ দূৰৰ গ্ৰহ" },
      facts: {
        en: {
          type: "Ice giant",
          distance: "449.5 crore km (30.1 AU)",
          diameter: "49,244 km",
          year: "164.8 Earth years",
          day: "16 hours 6 minutes",
          moons: "16 known (2026)",
          temp: "About -201 °C at 1 bar"
        },
        as: {
          type: "বৰফীয় দানৱ গ্ৰহ",
          distance: "449.5 কোটি km (30.1 AU)",
          diameter: "49,244 km",
          year: "164.8 বছৰ",
          day: "16 ঘণ্টা 6 মিনিট",
          moons: "16 টা (2026 লৈ)",
          temp: "1 bar স্তৰত প্ৰায় -201 °C"
        }
      },
      examPoint: {
        en: "Neptune was found in 1846 by calculation before anyone saw it, and it holds the fastest winds in the solar system — near 2,100 km per hour — and it has faint rings.",
        as: "নেপচুনক 1846 চনত গণনাৰ দ্বাৰাই বিচাৰি পোৱা হৈছিল, দেখা পোৱাৰ আগতেই। সৌৰজগতৰ আটাইতকৈ বেগী বতাহ (প্ৰায় 2,100 km প্ৰতি ঘণ্টা) ইয়াতেই, আৰু ইয়াৰ ম্লান বলয়ো আছে।"
      }
    }
  ]
};
