(()=>{"use strict";const u={categories:[],topicMap:{},topicIndex:[],ready:!1,page:0,lang:"as",uiLang:"en",mock:null,isGeneratingPdf:!1,mockSetCache:{},examMockSetCache:{},mockSetCount:{},mockLiveCounts:{},exams:null,examQuestionTotal:0,examTotalLoaded:!1,examTotalPromise:null,counts:null,questionsTotal:0,pdfsTotal:0,topicsTotal:0,mockTotal:0,caCounts:null,caQuestionTotal:0,caTotalPromise:null,searchCorpusReady:!1},Pe=20,ca=5,Os=!1,qt=["assam-police-si","assam-police","adre-grade-3","adre-grade-4","dhs-dme","dhs-dme-technical","dhs-dme-grade-4","rrb-ntpc"],Qe=e=>ht(e)&&qt.includes(e.id),da=e=>!Os&&qt.includes(e),Ns=["assam-police-si","assam-police","adre-grade-3","adre-grade-4","dhs-dme-technical","dhs-dme","dhs-dme-grade-4","rrb-ntpc","guwahati-hc"],Gs=e=>e.map((t,a)=>({e:t,i:a})).sort((t,a)=>{const s=n=>{if(!Qe(n.e))return 1e3;const o=Ns.indexOf(n.e.id);return o===-1?500:o};return s(t)-s(a)||t.i-a.i}).map(t=>t.e),pa=21,b=(e,t=document)=>t.querySelector(e),M=(e,t=document)=>Array.from(t.querySelectorAll(e));let Ye=null,Ve=null,Ke=null;function Pt(e,t){return new Promise((a,s)=>{const n=document.createElement("script");let o=!1;const i=r=>{o||(o=!0,clearTimeout(l),n.onload=n.onerror=null,r?(n.parentNode&&n.parentNode.removeChild(n),s(r)):a())},l=setTimeout(()=>i(new Error("Timed out loading "+e)),t||15e3);n.src=e,n.async=!0,n.onload=()=>i(),n.onerror=()=>i(new Error("Failed to load "+e)),document.head.appendChild(n)})}async function ua(e,t){let a=null;for(let s=0;s<e.length;s++)try{await Pt(e[s],t);return}catch(n){a=n}throw a||new Error("Failed to load script")}function _s(e,t){if(document.getElementById(e))return;const a=document.createElement("link");a.id=e,a.rel="stylesheet",a.href=t,document.head.appendChild(a)}function Ws(){return typeof window.renderMathInElement=="function"?Promise.resolve():(Ke||(_s("katex-css","https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css"),Ke=Pt("https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js").then(()=>Pt("https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js")).catch(e=>{throw Ke=null,e})),Ke)}const Us=["https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js","https://cdn.jsdelivr.net/npm/html2canvas@1.4.1/dist/html2canvas.min.js","https://unpkg.com/html2canvas@1.4.1/dist/html2canvas.min.js"],Qs=["https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js","https://cdn.jsdelivr.net/npm/jspdf@2.5.1/dist/jspdf.umd.min.js","https://unpkg.com/jspdf@2.5.1/dist/jspdf.umd.min.js"];function ma(){return window.html2canvas?Promise.resolve():(Ve||(Ve=ua(Us,15e3).catch(e=>{throw Ve=null,e})),Ve)}function Ys(){const e=window.AxomexamApp||window.AxoApp;return!!(e&&typeof e.platform=="function")}function Vs(){return window.jspdf&&window.html2canvas?Promise.resolve():(Ye||(Ye=(async()=>{window.html2canvas||await ma(),window.jspdf||await ua(Qs,15e3)})().catch(e=>{throw Ye=null,e})),Ye)}const Fi=`
    <svg width="152" height="30" viewBox="0 0 152 30" fill="none" xmlns="http://www.w3.org/2000/svg" style="display:inline-block; vertical-align:middle;">
      <defs>
        <linearGradient id="gradLogo" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#6366f1" />
          <stop offset="100%" stop-color="#3b82f6" />
        </linearGradient>
      </defs>
      <rect width="30" height="30" rx="8" fill="url(#gradLogo)"/>
      <text x="15" y="21" fill="#ffffff" font-family="'Plus Jakarta Sans', Arial, sans-serif" font-weight="900" font-size="16" text-anchor="middle">A</text>
      <text x="38" y="21" fill="currentColor" style="color:var(--ink, #0f172a);" font-family="'Plus Jakarta Sans', Arial, sans-serif" font-weight="900" font-size="16" letter-spacing="-0.4">axomexam<tspan fill="#3b82f6">.in</tspan></text>
    </svg>
  `,ha=`
    <svg width="146" height="28" viewBox="0 0 146 28" fill="none" xmlns="http://www.w3.org/2000/svg" style="display:inline-block; vertical-align:middle;">
      <defs>
        <linearGradient id="gradLogoPdf" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#6366f1" />
          <stop offset="100%" stop-color="#3b82f6" />
        </linearGradient>
      </defs>
      <rect width="28" height="28" rx="7" fill="url(#gradLogoPdf)"/>
      <text x="14" y="19.5" fill="#ffffff" font-family="'Plus Jakarta Sans', Arial, sans-serif" font-weight="900" font-size="15" text-anchor="middle">A</text>
      <text x="36" y="19.5" fill="#0f172a" font-family="'Plus Jakarta Sans', Arial, sans-serif" font-weight="900" font-size="15" letter-spacing="-0.3">axomexam<tspan fill="#2563eb">.in</tspan></text>
    </svg>
  `;function d(e){if(typeof I18N<"u"){const t=I18N[u.uiLang]||I18N.en||I18N.as;if(t&&t[e])return t[e];if(I18N.en&&I18N.en[e])return I18N.en[e]}return e}function C(e){if(typeof I18N<"u"){const t=u.lang||"en",a=I18N[t];if(a&&a[e])return a[e];if(I18N.en&&I18N.en[e])return I18N.en[e]}return e}function D(e,t){return typeof I18N<"u"&&I18N[t]&&I18N[t][e]?I18N[t][e]:d(e)}function ie(e,t){return String(d(e)).replace(/\{(\w+)\}/g,(a,s)=>Object.prototype.hasOwnProperty.call(t,s)?String(t[s]):a)}function Je(e,t){return String(C(e)).replace(/\{(\w+)\}/g,(a,s)=>Object.prototype.hasOwnProperty.call(t,s)?String(t[s]):a)}function Tt(e,t,a){return String(D(e,t)).replace(/\{(\w+)\}/g,(s,n)=>Object.prototype.hasOwnProperty.call(a,n)?String(a[n]):s)}function x(e){if(e==null)return"";if(typeof e=="string")return e;const t=u.lang||"en";return e[t]||e.en||e.as||""}function ee(e){if(e==null)return"";if(typeof e=="string")return e;const t=u.uiLang||"en";return e[t]||e.en||e.as||""}function fa(e){const t=k(e,"en"),a=k(e,"as"),s=a&&a!==t?`<span class="cat-as">${c(a)}</span>`:"";return`<b>${c(t)}</b>${s}`}function Lt(e,t){const a=k(e,"en"),s=k(e,"as"),n=s&&s!==a?`<span class="sub-as">${c(s)}</span>`:"";return`<span style="font-weight:600; font-size:${t}; color:var(--ink,#0f172a);">${c(a)}</span>${n}`}const Ks={gk:"General Knowledge carries a large weight in almost every Assam recruitment examination. It combines Assam-specific history, literature, geography, art and culture with Indian polity, history, geography and economics. Because the section is factual and predictable, consistent revision usually converts into a high, reliable score in ADRE, Assam Police and APSC papers.","assam-history":"Assam History covers the ancient Kamarupa kingdom and its rulers, the medieval Ahom and Koch dynasties, the Burmese invasions and the Treaty of Yandabo, and the colonial and freedom-struggle period. Questions generally test dynasties, capitals, battles, treaties and administrative reforms.","assam-literature":"Assam Literature spans the pre-Vaishnavite period, Sankaradeva and the Vaishnavite age, the Ahom-era chronicles, and the modern era from Arunodoi to Jonaki. Aspirants are asked about authors, works, literary movements and major awards.","indian-history":"Indian History covers ancient civilisations, the Mauryas and Guptas, medieval Sultanates and the Mughals, and the modern freedom movement. Questions focus on timelines, personalities, administrative systems and landmark events.",polity:"Political Science covers the Indian Constitution, fundamental rights and duties, the Union and State machinery, panchayati raj, and Assam-specific provisions such as the Sixth Schedule and Article 371B. It is a high-scoring, factual section.",geography:"Geography covers physical, economic and social geography with dedicated blocks on the rivers, hills, climate and resources of Assam, alongside Indian and world geography. Map-based and location questions are common.",economics:"Economics covers basic economic concepts, Indian economic policy and planning, budgeting and banking, along with the agriculture and industry of Assam. Questions are mostly conceptual and current-affairs linked.","art-culture":"Art and Culture covers the festivals, dance, music, crafts, temples and heritage of Assam and India. Questions test classical dances, musical instruments, festivals, monuments and folk traditions.",math:"Mathematics tests numerical ability and quantitative aptitude and is one of the biggest scoring areas in ADRE, Assam Police, SSC and Railway tests. It brings together arithmetic, advanced math and statistics with data interpretation.",arithmetic:"Arithmetic covers percentages, profit and loss, ratio and proportion, averages, time-speed-distance, time and work, simple and compound interest, and mensuration. These topics carry the largest number of questions in state recruitment papers.","advanced-math":"Advanced Math covers algebra, geometry, trigonometry, number systems and higher-level problem solving. It is especially useful for APSC, SSC and technical posts.","statistics-and-data-interpretation":"Statistics and Data Interpretation covers averages, measures of central tendency, tables, bar and pie charts, and line graphs. The focus is on fast calculation and reading data accurately.",science:"General Science covers Physics, Chemistry and Biology at a Class 6 to 10 level, which is the standard followed by Assam government recruitment tests. Questions test everyday science, definitions, units and simple applications.",physics:"Physics covers motion, force, work and energy, gravitation, heat, light, sound, electricity and magnetism, and the basics of modern physics. Units, definitions and simple numericals are frequently asked.",chemistry:"Chemistry covers matter, atoms and molecules, the periodic table, acids and bases, metals and non-metals, and everyday chemistry. Chemical formulae and common reactions are important.",biology:"Biology covers the human body and its systems, nutrition and health, plants, cell biology, ecology and the environment. Health and disease questions are common in Assam Police and ADRE tests.",reasoning:"Reasoning Ability tests logical and analytical thinking through verbal, non-verbal and critical reasoning questions. Because speed and accuracy decide the score, timed practice is essential.","verbal-reasoning":"Verbal Reasoning covers series, coding-decoding, blood relations, direction sense, analogy and classification. Most questions become quick to solve with regular practice.","analytical-critical-reasoning":"Analytical and Critical Reasoning covers statements and conclusions, assumptions, syllogism, seating arrangement and puzzles. It rewards careful reading over guesswork.","non-verbal-reasoning":"Non-Verbal Reasoning covers figure series, mirror and water images, paper folding, embedded figures and pattern completion. Spatial visualisation is the main skill tested.",english:"General English tests grammar, vocabulary, sentence structure and comprehension. It appears in ADRE, Assam Police, SSC and Railway exams and is relatively easy to score with steady revision.","parts-of-speech":"Parts of Speech covers nouns, pronouns, verbs, adjectives, adverbs, prepositions, conjunctions and interjections, and how each of them functions inside a sentence.",grammar:"Grammar covers tenses, articles, subject-verb agreement, active and passive voice, direct and indirect speech, and common error spotting.","sentence-structure":"Sentence Structure covers sentence types, phrases and clauses, sentence correction, and paragraph organisation and ordering.",vocabulary:"Vocabulary covers synonyms, antonyms, one-word substitutions, idioms and phrases, and spelling. Regular reading and short word lists help the most.",computer:"Computer Awareness tests the fundamentals of computers, software and operating systems, MS Office, networking and the internet, cyber security, DBMS and number systems. It is a quick-scoring section in ADRE and other state tests.","fundamentals-hardware":"Computer Fundamentals and Hardware covers input and output devices, memory, storage, the CPU and the generations of computers.","software-os":"Software and Operating Systems covers types of software, the functions of an operating system, file management, and common Windows and Linux features.","ms-office-suite":"MS Office Suite covers Microsoft Word, Excel and PowerPoint, including commonly used menu options, shortcuts and formulas.","networking-internet":"Networking and Internet covers network types and topologies, IP addresses, protocols such as HTTP and FTP, browsers, email and internet services.","cyber-security":"Cyber Security covers online threats such as viruses, malware, phishing and hacking, along with passwords, encryption and safe internet practices.","dbms-number-shortcuts":"DBMS, Number System and Shortcuts covers database basics, number system conversions, and keyboard shortcuts with their common uses.",articles:"Articles are long-form, easy-reading study pieces that explain a topic in depth and in simple bilingual language, so you can build conceptual clarity before attempting questions.","assam-police":"Assam Police previous year papers help you understand the actual question pattern, difficulty level and frequently repeated topics for Sub-Inspector and Constable recruitment conducted by SLPRB.","dhs-dme":"DHS and DME previous year papers cover the question patterns for Directorate of Health Services and Directorate of Medical Education recruitment in Assam.","guwahati-hc":"Guwahati High Court previous year papers cover the pattern for Grade III, Grade IV, Junior Assistant (JAA) and related recruitment under the High Court of Assam.",railway:"Railway previous year papers cover NTPB, Group D, ALP and related central railway recruitment patterns, including the computer-based test structure.",ssc:"SSC previous year papers cover CGL, CHSL, MTS and related central government recruitment patterns, useful for candidates preparing for both central and state posts."},ga={gk:"প্ৰায় প্ৰতিটো অসম নিয়োগ পৰীক্ষাত সাধাৰণ জ্ঞানৰ ভাৰ যথেষ্ট বেছি। ইয়াত অসম-নিৰ্দিষ্ট ইতিহাস, সাহিত্য, ভূগোল, কলা-সংস্কৃতিৰ লগতে ভাৰতীয় ৰাজনীতি, ইতিহাস, ভূগোল আৰু অৰ্থনীতি সন্নিৱিষ্ট। শিতানটো তথ্যভিত্তিক আৰু পূৰ্বানুমেয় হোৱাৰ বাবে নিয়মীয়া পুনৰালোচনাই ADRE, অসম আৰক্ষী আৰু APSC ৰ প্ৰশ্নকাকতত উচ্চ আৰু নিৰ্ভৰযোগ্য নম্বৰলৈ ৰূপান্তৰিত হয়।","assam-history":"অসমৰ ইতিহাসত প্ৰাচীন কামৰূপ ৰাজ্য আৰু তাৰ শাসকসকল, মধ্যযুগীয় আহোম আৰু কোচ ৰাজবংশ, বৰ্মী আক্ৰমণ আৰু য়াণ্ডাবু সন্ধি, লগতে উপনিবেশিক আৰু স্বাধীনতা-সংগ্ৰামৰ কাল সামৰি লোৱা হৈছে। প্ৰশ্নত সাধাৰণতে ৰাজবংশ, ৰাজধানী, যুদ্ধ, সন্ধি আৰু প্ৰশাসনিক সংস্কাৰৰ ওপৰত গুৰুত্ব দিয়া হয়।","assam-literature":"অসমীয়া সাহিত্যই প্ৰাক-বৈষ্ণৱ যুগ, শংকৰদেৱ আৰু বৈষ্ণৱ যুগ, আহোম-যুগৰ বুৰঞ্জী, আৰু অৰুণোদয়ৰ পৰা জোনাকীলৈকে আধুনিক যুগ সামৰি লৈছে। প্ৰাৰ্থীসকলক লেখক, ৰচনা, সাহিত্যিক আন্দোলন আৰু প্ৰধান বঁটাৰ বিষয়ে সোধা হয়।","indian-history":"ভাৰতৰ ইতিহাসত প্ৰাচীন সভ্যতা, মৌৰ্য আৰু গুপ্ত, মধ্যযুগীয় চুলতানী আৰু মোগল, আৰু আধুনিক স্বাধীনতা আন্দোলন সামৰি লোৱা হৈছে। প্ৰশ্নত সময়ৰেখা, ব্যক্তিত্ব, প্ৰশাসনিক ব্যৱস্থা আৰু যুগান্তকাৰী ঘটনাৰ ওপৰত গুৰুত্ব দিয়া হয়।",polity:"ৰাজনীতি বিজ্ঞানত ভাৰতীয় সংবিধান, মৌলিক অধিকাৰ আৰু কৰ্তব্য, সংঘ আৰু ৰাজ্যৰ শাসন-ব্যৱস্থা, পঞ্চায়তী ৰাজ, আৰু ষষ্ঠ অনুসূচী তথা অনুচ্ছেদ 371B ৰ দৰে অসম-নিৰ্দিষ্ট বিধান সামৰি লোৱা হৈছে। ই এক উচ্চ নম্বৰ দিয়া, তথ্যভিত্তিক শিতান।",geography:"ভূগোলত ভৌতিক, অৰ্থনৈতিক আৰু সামাজিক ভূগোল সামৰি লোৱা হৈছে, লগতে অসমৰ নদ-নদী, পাহাৰ, জলবায়ু আৰু সম্পদৰ ওপৰত সুকীয়া অংশ, আৰু ভাৰতীয় তথা বিশ্ব ভূগোল। মানচিত্ৰভিত্তিক আৰু স্থান-সংক্ৰান্ত প্ৰশ্ন সঘনাই আহে।",economics:"অৰ্থনীতিত মূল অৰ্থনৈতিক ধাৰণা, ভাৰতীয় অৰ্থনৈতিক নীতি আৰু পৰিকল্পনা, বাজেট আৰু বেংকিং, লগতে অসমৰ কৃষি আৰু উদ্যোগ সামৰি লোৱা হৈছে। প্ৰশ্নবোৰ বেছিভাগ ধাৰণাগত আৰু চলিত ঘটনাৱলীৰ সৈতে সংযুক্ত।","art-culture":"কলা আৰু সংস্কৃতিত অসম আৰু ভাৰতৰ উৎসৱ, নৃত্য, সংগীত, হস্তশিল্প, মন্দিৰ আৰু ঐতিহ্য সামৰি লোৱা হৈছে। প্ৰশ্নত শাস্ত্ৰীয় নৃত্য, সংগীত-যন্ত্ৰ, উৎসৱ, স্মৃতিস্তম্ভ আৰু লোক-পৰম্পৰা পৰীক্ষা কৰা হয়।",math:"গণিতে সংখ্যাগত দক্ষতা আৰু পৰিমাণগত অভিৰুচি পৰীক্ষা কৰে আৰু ADRE, অসম আৰক্ষী, SSC আৰু ৰে'লৱে পৰীক্ষাৰ আটাইতকৈ বেছি নম্বৰ দিয়া ক্ষেত্ৰসমূহৰ এটা। ইয়াত পাটিগণিত, উচ্চ গণিত আৰু তথ্য বিশ্লেষণসহ পৰিসংখ্যা একত্ৰিত কৰা হৈছে।",arithmetic:"পাটিগণিতত শতকৰা, লাভ-লোকচান, অনুপাত আৰু সমানুপাত, গড়, সময়-দূৰত্ব, সময় আৰু কাম, সৰল আৰু যৌগিক সুত, আৰু ক্ষেত্ৰমিতি সামৰি লোৱা হৈছে। ৰাজ্যিক নিয়োগৰ প্ৰশ্নকাকতত এই বিষয়বোৰৰ পৰাই আটাইতকৈ বেছি প্ৰশ্ন আহে।","advanced-math":"উচ্চ গণিতত বীজগণিত, জ্যামিতি, ত্ৰিকোণমিতি, সংখ্যা প্ৰণালী আৰু উচ্চস্তৰৰ সমস্যা সমাধান সামৰি লোৱা হৈছে। ই বিশেষকৈ APSC, SSC আৰু কাৰিকৰী পদৰ বাবে উপযোগী।","statistics-and-data-interpretation":"পৰিসংখ্যা আৰু তথ্য বিশ্লেষণত গড়, কেন্দ্ৰীয় প্ৰৱণতাৰ মাপ, তালিকা, দণ্ড আৰু পাই চিত্ৰ, আৰু ৰৈখিক লেখ সামৰি লোৱা হৈছে। ইয়াৰ মূল লক্ষ্য দ্ৰুত গণনা আৰু তথ্য শুদ্ধভাৱে পঢ়া।",science:"সাধাৰণ বিজ্ঞানত ষষ্ঠৰ পৰা দশম শ্ৰেণীৰ স্তৰত পদাৰ্থ বিজ্ঞান, ৰসায়ন বিজ্ঞান আৰু জীৱ বিজ্ঞান সামৰি লোৱা হৈছে, যি অসম চৰকাৰৰ নিয়োগ পৰীক্ষাত অনুসৰণ কৰা মান। প্ৰশ্নত দৈনন্দিন বিজ্ঞান, সংজ্ঞা, একক আৰু সৰল প্ৰয়োগ পৰীক্ষা কৰা হয়।",physics:"পদাৰ্থ বিজ্ঞানত গতি, বল, কাম আৰু শক্তি, মহাকৰ্ষণ, তাপ, পোহৰ, ধ্বনি, বিদ্যুৎ আৰু চুম্বকত্ব, আৰু আধুনিক পদাৰ্থ বিজ্ঞানৰ মূল কথা সামৰি লোৱা হৈছে। একক, সংজ্ঞা আৰু সৰল সংখ্যাগত প্ৰশ্ন সঘনাই সোধা হয়।",chemistry:"ৰসায়ন বিজ্ঞানত পদাৰ্থ, পৰমাণু আৰু অণু, পৰ্যায়বৃত্ত তালিকা, অম্ল আৰু ক্ষাৰক, ধাতু আৰু অধাতু, আৰু দৈনন্দিন ৰসায়ন সামৰি লোৱা হৈছে। ৰাসায়নিক সংকেত আৰু সাধাৰণ বিক্ৰিয়া গুৰুত্বপূৰ্ণ।",biology:"জীৱ বিজ্ঞানত মানৱ শৰীৰ আৰু তাৰ তন্ত্ৰ, পুষ্টি আৰু স্বাস্থ্য, উদ্ভিদ, কোষ বিজ্ঞান, পৰিৱেশ বিজ্ঞান আৰু পৰিৱেশ সামৰি লোৱা হৈছে। অসম আৰক্ষী আৰু ADRE পৰীক্ষাত স্বাস্থ্য আৰু ৰোগ-সংক্ৰান্ত প্ৰশ্ন সঘনাই আহে।",reasoning:"যুক্তি আৰু মানসিক ক্ষমতাই ভাষিক, চিত্ৰভিত্তিক আৰু বিশ্লেষণাত্মক যুক্তিতৰ্কৰ জৰিয়তে যুক্তি আৰু বিশ্লেষণাত্মক চিন্তা পৰীক্ষা কৰে। গতি আৰু শুদ্ধতাই নম্বৰ নিৰ্ধাৰণ কৰে বাবে সময়বদ্ধ অনুশীলন অতি প্ৰয়োজনীয়।","verbal-reasoning":"ভাষিক যুক্তিতৰ্কত শ্ৰেণী, সংকেত-আবোৰণ, ৰক্তসম্পৰ্ক, দিশ-জ্ঞান, সাদৃশ্য আৰু শ্ৰেণীবিভাজন সামৰি লোৱা হৈছে। নিয়মীয়া অনুশীলনৰ লগে লগে বেছিভাগ প্ৰশ্ন দ্ৰুতভাৱে সমাধান কৰিব পৰা যায়।","analytical-critical-reasoning":"বিশ্লেষণাত্মক আৰু সমালোচনাত্মক যুক্তিতৰ্কত উক্তি আৰু সিদ্ধান্ত, অনুমান, ন্যায়-নিৰ্ণয়, আসন-বিন্যাস আৰু ধাঁধা সামৰি লোৱা হৈছে। ই অনুমানতকৈ সাৱধানে পঢ়াৰ ওপৰত গুৰুত্ব দিয়ে।","non-verbal-reasoning":"চিত্ৰভিত্তিক যুক্তিতৰ্কত চিত্ৰ শ্ৰেণী, দাপোণ আৰু জল প্ৰতিবিম্ব, কাগজ ভাঁজ, অন্তৰ্নিহিত চিত্ৰ আৰু আৰ্হি সম্পূৰ্ণ কৰা সামৰি লোৱা হৈছে। ইয়াত মূলত স্থানিক কল্পনাশক্তি পৰীক্ষা কৰা হয়।",english:"সাধাৰণ ইংৰাজীয়ে ব্যাকৰণ, শব্দভাণ্ডাৰ, বাক্য গঠন আৰু বুজি-পঢ়াৰ ক্ষমতা পৰীক্ষা কৰে। ই ADRE, অসম আৰক্ষী, SSC আৰু ৰে'লৱে পৰীক্ষাত আহে আৰু নিয়মীয়া পুনৰালোচনাৰে তুলনামূলকভাৱে সহজে নম্বৰ পোৱা যায়।","parts-of-speech":"পদ প্ৰকাৰণত বিশেষ্য, সৰ্বনাম, ক্ৰিয়া, বিশেষণ, ক্ৰিয়া-বিশেষণ, সম্বন্ধবাচক, সংযোজক আৰু আবেগসূচক সামৰি লোৱা হৈছে, আৰু বাক্যত প্ৰতিটোৰ কাৰ্য বৰ্ণনা কৰা হৈছে।",grammar:"ব্যাকৰণত কাল, নিৰ্দেশক, কৰ্তা-ক্ৰিয়াৰ মিল, কৰ্তৃবাচ্য আৰু কৰ্মবাচ্য, প্ৰত্যক্ষ আৰু পৰোক্ষ উক্তি, আৰু সাধাৰণ ভুল চিনাক্তকৰণ সামৰি লোৱা হৈছে।","sentence-structure":"বাক্য গঠনত বাক্যৰ প্ৰকাৰ, বাক্যাংশ আৰু উপবাক্য, বাক্য সংশোধন, আৰু অনুচ্ছেদ সংগঠন আৰু ক্ৰমবিন্যাস সামৰি লোৱা হৈছে।",vocabulary:"শব্দভাণ্ডাৰত সমাৰ্থক শব্দ, বিপৰীত শব্দ, এক-শব্দ প্ৰতিস্থাপন, বাগধাৰা আৰু বাক্যাংশ, আৰু বানান সামৰি লোৱা হৈছে। নিয়মীয়া পঢ়া আৰু চুটি শব্দ-তালিকাই আটাইতকৈ বেছি সহায় কৰে।",computer:"কম্পিউটাৰ সজাগতাই কম্পিউটাৰৰ মূল কথা, ছফ্টৱেৰ আৰু অপাৰেটিং চিষ্টেম, MS Office, নেটৱৰ্কিং আৰু ইণ্টাৰনেট, চাইবাৰ সুৰক্ষা, DBMS আৰু সংখ্যা প্ৰণালী পৰীক্ষা কৰে। ADRE আৰু অন্যান্য ৰাজ্যিক পৰীক্ষাত ই দ্ৰুত নম্বৰ দিয়া শিতান।","fundamentals-hardware":"কম্পিউটাৰৰ মূল কথা আৰু হাৰ্ডৱেৰত ইনপুট আৰু আউটপুট যন্ত্ৰ, স্মৃতি, সংৰক্ষণ, CPU আৰু কম্পিউটাৰৰ প্ৰজন্ম সামৰি লোৱা হৈছে।","software-os":"ছফ্টৱেৰ আৰু অপাৰেটিং চিষ্টেমত ছফ্টৱেৰৰ প্ৰকাৰ, অপাৰেটিং চিষ্টেমৰ কাৰ্য, ফাইল পৰিচালনা, আৰু Windows আৰু Linux ৰ সাধাৰণ বৈশিষ্ট্য সামৰি লোৱা হৈছে।","ms-office-suite":"MS Office Suite ত Microsoft Word, Excel আৰু PowerPoint সামৰি লোৱা হৈছে, লগতে সঘনাই ব্যৱহৃত মেনু বিকল্প, চৰ্টকাট আৰু সূত্ৰ।","networking-internet":"নেটৱৰ্কিং আৰু ইণ্টাৰনেটত নেটৱৰ্কৰ প্ৰকাৰ আৰু ট'পলজি, IP ঠিকনা, HTTP আৰু FTP ৰ দৰে প্ৰট'কল, ব্ৰাউজাৰ, ইমেইল আৰু ইণ্টাৰনেট সেৱা সামৰি লোৱা হৈছে।","cyber-security":"চাইবাৰ সুৰক্ষাত ভাইৰাছ, মেলৱেৰ, ফিশ্বিং আৰু হেকিঙৰ দৰে অনলাইন ভাবুকি, লগতে সুৰক্ষিত ইণ্টাৰনেট অভ্যাস সামৰি লোৱা হৈছে।","dbms-number-shortcuts":"DBMS, সংখ্যা প্ৰণালী আৰু চৰ্টকাটত ডাটাবেছৰ মূল কথা, সংখ্যা প্ৰণালীৰ ৰূপান্তৰ, আৰু কীব'ৰ্ড চৰ্টকাট সামৰি লোৱা হৈছে।",articles:"প্ৰবন্ধবোৰ হৈছে দীঘলীয়া, সহজ-পঢ়া অধ্যয়ন ৰচনা যিয়ে এটা বিষয় গভীৰভাৱে আৰু সৰল ভাষাত ব্যাখ্যা কৰে। সংগ্ৰহটোৱে সাধাৰণ জ্ঞান, গণিত, সাধাৰণ বিজ্ঞান, যুক্তি, সাধাৰণ ইংৰাজী আৰু কম্পিউটাৰ সজাগতা সামৰি লৈছে।","assam-police":"অসম আৰক্ষীৰ বিগত বছৰৰ প্ৰশ্নকাকতে প্ৰকৃত প্ৰশ্নৰ আৰ্হি, কঠিনতা আৰু বাৰে বাৰে অহা বিষয়সমূহ বুজিবলৈ সহায় কৰে। এই পৃষ্ঠাৰ পৰা আপুনি প্ৰশ্নকাকত ডাউনলোড কৰি পৰীক্ষাৰ আগতে অনুশীলন কৰিব পাৰে।","dhs-dme":"DHS আৰু DME ৰ বিগত বছৰৰ প্ৰশ্নকাকতে স্বাস্থ্য সেৱা সঞ্চালকালয় (DHS) আৰু চিকিৎসা শিক্ষা সঞ্চালকালয় (DME) ৰ পৰীক্ষাৰ প্ৰশ্নৰ আৰ্হি সামৰি লৈছে। এই প্ৰশ্নকাকতসমূহে প্ৰকৃত পৰীক্ষাৰ প্ৰস্তুতিৰ বাবে সহায় কৰে।","guwahati-hc":"গুৱাহাটী উচ্চ ন্যায়ালয়ৰ বিগত বছৰৰ প্ৰশ্নকাকতে গ্ৰেড III, গ্ৰেড IV, জুনিয়ৰ সহায়ক আৰু অন্যান্য পদৰ প্ৰশ্নৰ আৰ্হি সামৰি লৈছে। এই প্ৰশ্নকাকতসমূহে প্ৰকৃত পৰীক্ষাৰ প্ৰস্তুতিৰ বাবে সহায় কৰে।",railway:"ৰে'লৱেৰ বিগত বছৰৰ প্ৰশ্নকাকতে NTPC, Group D, ALP আৰু সম্পৰ্কিত কেন্দ্ৰীয় ৰে'লৱে নিয়োগ পৰীক্ষাৰ প্ৰশ্নৰ আৰ্হি সামৰি লৈছে। এই প্ৰশ্নকাকতসমূহে প্ৰকৃত পৰীক্ষাৰ প্ৰস্তুতিৰ বাবে সহায় কৰে।"},ba={arithmetic:{title:"Arithmetic Questions and Short Tricks for ADRE, APSC and Assam Police | axomexam",meta:"Free arithmetic practice for ADRE 2.0, Assam Police, APSC, SSC and Railway exams. Percentage, profit and loss, ratio, average, time and work, SI and CI with bilingual explanations.",lead:["Arithmetic is the backbone of the quantitative aptitude section in almost every Assam government recruitment examination. ADRE Grade 3 and Grade 4, Assam Police Constable and Sub-Inspector, APSC CCE, DHS, DME, Gauhati High Court, SSC and Railway papers all test the same core arithmetic chapters, and these questions often decide whether a candidate clears the cut-off.","On axomexam the subject is organised chapter by chapter so that you can build speed and accuracy step by step. Every topic links to a practice set with worked solutions in English and Assamese, so you learn the exact method the examiner expects instead of memorising individual answers."],sections:[{h:"Why arithmetic decides your mathematics score",p:["Numerical ability usually carries 15 to 25 questions in Assam recruitment papers and arithmetic forms the largest share of that block. The questions are formula-based and repetitive, which means a well-practised candidate can solve them quickly and score reliably. Because the same chapters repeat across state and central exams, one solid round of arithmetic preparation pays off in several tests at the same time."]},{h:"Arithmetic chapters covered on axomexam",list:["Number System and Simplification — divisibility rules, HCF, LCM, remainders, surds and fast calculation.","Percentage — increase and decrease, successive change and percentage-based word problems.","Ratio and Proportion — direct and inverse proportion and division of quantities.","Profit, Loss and Discount — cost price, selling price, marked price, successive discounts and dishonest-dealer problems.","Average — simple average, weighted average and average age and speed problems.","Time and Work — efficiency, work and wages and pipes and cisterns.","Time, Speed and Distance — relative speed, problems on trains, boats and streams.","Simple and Compound Interest — instalments, growth and depreciation.","Mensuration — area, perimeter, volume and surface area of standard shapes.","Problems on Ages, Partnership and Mixture and Alligation."]},{h:"Most repeated arithmetic chapters in ADRE and Assam Police",p:["Based on past papers, the following chapters appear again and again and deserve extra revision: percentage, profit and loss, ratio and proportion, average, time and work, time–speed–distance, simple and compound interest, and mensuration. If you are short on time, master these eight first."]},{h:"How to prepare arithmetic for Assam exams",list:["Learn the formula or short method for a chapter before attempting its questions.","Solve 15 to 20 questions per topic every day and time yourself with a stopwatch.","Keep a formula notebook and revise it for five minutes before each practice session.","Read the explanation for every wrong answer and note the exact reason for the mistake.","Re-attempt the same set after three days and check whether your accuracy has improved.","Take a full timed mock test every week to get used to exam-day pressure."]},{h:"Common mistakes to avoid",list:["Rushing through reading and misreading values such as 'less than' and 'more than'.","Skipping the units and mixing percentages with absolute numbers.","Solving every question the long way instead of using short tricks.","Ignoring mensuration because it looks difficult — it is one of the most predictable chapters."]}],faqs:[{q:"Which arithmetic topics are most important for ADRE 2.0?",a:"Percentage, profit and loss, ratio and proportion, average, time and work, time–speed–distance, simple and compound interest and mensuration carry the highest marks. Practise these before the less frequently asked chapters."},{q:"How can I improve my speed in arithmetic calculations?",a:"Use tables up to 20, squares up to 30, and percentage-to-fraction conversions. Practise with a timer and use approximation wherever the options allow it."},{q:"Is arithmetic in Assam Police exams difficult?",a:"No. Assam Police arithmetic stays close to the standard patterns. With regular practice and correct basics, most candidates can attempt the entire section comfortably."},{q:"Can I practise arithmetic in Assamese on axomexam?",a:"Yes. Questions and explanations are bilingual. You can switch between Assamese and English at any time, so the same concept is reinforced in both languages."},{q:"How much time should I give to arithmetic every day?",a:"One to one-and-a-half hours of focused practice is enough for most aspirants. Spend the first 20 minutes on formulas and the rest on timed questions and error review."},{q:"Is arithmetic practice on axomexam free?",a:"Yes. Every practice set, explanation and PDF note on axomexam.in is completely free. There is no login, subscription or hidden charge."}]},"non-verbal-reasoning":{title:"Non-Verbal Reasoning Questions with Answers for ADRE and APSC | axomexam",meta:"Practice non-verbal reasoning for ADRE, Assam Police, APSC, SSC and Railway exams. Figure series, mirror and water images, paper folding, embedded figures, figure matrix, cube and dice.",lead:["Non-verbal reasoning tests how quickly you can read visual information such as figures, patterns, shapes and spatial arrangements. It does not depend on language or vocabulary, so the marks are decided purely by your powers of observation and practice.","This section appears in ADRE, Assam Police, APSC CCE, SSC, Railway and many other recruitment tests. On axomexam every chapter links to a practice set with clear visual explanations so you can train your eye to spot the rule behind each figure quickly."],sections:[{h:"What non-verbal reasoning actually tests",p:["Each question shows a sequence or a group of figures and asks you to find the next figure, the odd figure or the hidden figure. The underlying rule may involve rotation, reflection, addition or removal of parts, shading, or movement of elements. Once you identify the rule, the answer follows almost mechanically — which is why this section can become very high-scoring."]},{h:"Non-verbal reasoning chapters covered on axomexam",list:["Image Series — find the next figure by tracking rotation, growth and shading.","Image Analogy — apply the same relationship between a pair of figures.","Image Classification — pick the figure that does not fit the group.","Mirror Images — reflect a figure across a vertical mirror line.","Water Images — reflect a figure across a horizontal water line.","Paper Folding and Paper Cutting — visualise the punched pattern after unfolding.","Embedded Figures — locate a smaller figure hidden inside a larger one.","Completion of Incomplete Pattern — identify the missing piece of a design.","Figure Matrix — follow the row and column logic of a matrix of figures.","Counting of Figures — count triangles, squares or straight lines in a complex figure.","Cube and Dice — solve painted-cube, dice-rule and opposite-face problems.","Rule Detection and Shape Construction."]},{h:"Non-verbal reasoning preparation strategy",list:["Practise every chapter by drawing the figures yourself; the hand learns the pattern as fast as the eye.","For series questions, check rotation, number of elements, shading and symmetry one by one.","Memorise the dice rule and opposite-face tricks for cube and dice questions.","Solve at least 20 figures a day and note down the rule you missed for each wrong answer.","Use a mirror or folded paper for the first few mirror, water and paper-folding questions.","Attempt figure-based sets in timed blocks to build visual speed."]},{h:"Common mistakes to avoid",list:["Guessing the rule from the first two figures instead of checking it against all figures.","Confusing clockwise and anticlockwise rotation.","Losing track of the number of dots, lines or shaded parts.","Rushing through counting-figures questions, which need a systematic point-by-point count."]}],faqs:[{q:"Is non-verbal reasoning hard to prepare?",a:"No. It rewards consistent practice more than talent. Once you learn the standard rule types, most questions become quick and mechanical."},{q:"Which non-verbal topics are most important for ADRE and Assam Police?",a:"Image series, analogy, mirror and water images, paper folding and cutting, embedded figures and counting of figures are asked most frequently."},{q:"How do I solve cube and dice questions quickly?",a:"Learn the dice rule for adjacent and opposite faces and the counting rule for painted cubes. With these two methods most questions can be solved in a few seconds."},{q:"Can I practise non-verbal reasoning in Assamese?",a:"Yes. The practice sets and explanations are bilingual, so you can read them in Assamese or English and switch whenever you want."},{q:"How much daily practice does non-verbal reasoning need?",a:"Twenty to thirty figures a day is enough. Regular short sessions work better than occasional long ones for visual reasoning."},{q:"Is non-verbal reasoning practice free on axomexam?",a:"Yes. All practice sets, explanations and PDF notes on axomexam.in are completely free with no login or subscription."}]},"verbal-reasoning":{title:"Verbal Reasoning Questions and Practice for ADRE, APSC and Assam Police | axomexam",meta:"Free verbal reasoning practice for ADRE, Assam Police, APSC, SSC and Railway. Analogy, coding-decoding, blood relations, direction sense, series, syllogism and clock and calendar.",lead:["Verbal reasoning checks how well you can find patterns in words, numbers and letters, and how logically you can follow a set of statements. It is one of the most reliable scoring areas in the reasoning section because the patterns repeat year after year.","This page covers the full verbal reasoning syllabus for ADRE, Assam Police, APSC CCE, SSC and Railway exams. Each chapter links to a practice set with step-by-step bilingual explanations so that you understand the logic behind every answer."],sections:[{h:"Why verbal reasoning is high-scoring",p:["Most verbal reasoning questions follow a fixed set of rules — the same logic that has appeared in previous papers. Coding-decoding, blood relations, direction sense and series in particular can be mastered with a handful of techniques. Once the rules are clear, these questions take little time and rarely go wrong."]},{h:"Verbal reasoning chapters covered on axomexam",list:["Analogy — identify the relationship between a given pair of words or numbers.","Classification and Odd One Out — find the item that does not belong to the group.","Number Series, Alphabet Series and Alpha-Numeric Series.","Coding-Decoding — letter, number and symbol based coding rules.","Blood Relations — family trees, generations and coded relationships.","Direction and Distance Test — track movement and find the final direction.","Order and Ranking — arrange people by height, age, marks or position.","Alphabet Test and Word Formation.","Logical Venn Diagrams — decide the correct relationship between sets.","Syllogism — draw valid conclusions from given statements.","Clock and Calendar — angle, hands, odd days and day-of-the-week problems.","Mathematical Operations, Data Sufficiency and Input-Output."]},{h:"Verbal reasoning preparation strategy",list:["Learn the standard rule for each chapter, then solve fifty questions of that chapter.","For series, always check difference, ratio, square, cube and alternating patterns in order.","Draw blood-relation and direction questions on paper instead of solving them mentally.","Memorise the Venn diagram combinations and the odd-days table for calendar questions.","Maintain a log of every question where you guessed, and revise it before the exam.","Practise mixed sets so you learn to switch logic quickly under time pressure."]},{h:"Common mistakes to avoid",list:["Not reading the question carefully — one changed word can change the whole logic.","Assuming extra information that is not given, especially in syllogism.","Mixing up the direction of movement in direction-sense questions.","Spending too long on one puzzle instead of moving on and returning later."]}],faqs:[{q:"Which verbal reasoning topics are most important for ADRE?",a:"Coding-decoding, blood relations, direction sense, series, analogy and classification are the most frequently asked topics in ADRE and Assam Police papers."},{q:"Is verbal reasoning easier than non-verbal reasoning?",a:"Many candidates find verbal reasoning easier because the rules are clearly defined. Personal strength varies, so practise both and see where you score faster."},{q:"How do I solve coding-decoding questions quickly?",a:"Compare the given word with its code and note the shift in positions of letters and numbers. Once the shift is identified, apply it to the new word."},{q:"Can I prepare verbal reasoning in Assamese?",a:"Yes. Questions and explanations are available in both Assamese and English, and you can switch languages while reading."},{q:"How many reasoning questions should I solve daily?",a:"Fifty to sixty questions across two or three chapters is a healthy daily target, along with a review of every mistake."},{q:"Is verbal reasoning practice on axomexam free?",a:"Yes. Every practice set, explanation and PDF note on axomexam.in is completely free, with no login or subscription."}]},"analytical-critical-reasoning":{title:"Analytical and Critical Reasoning Practice for ADRE and APSC | axomexam",meta:"Practice analytical and critical reasoning for ADRE, APSC, Assam Police, SSC and Railway. Seating arrangement, puzzles, statement and assumption, conclusion, assertion and reason.",lead:["Analytical and critical reasoning measures how well you can organise information and judge arguments. It covers seating arrangements, complex puzzles, coded inequalities, and the statement-based chapters such as assumption, conclusion, argument and course of action.","This is the part of reasoning where careful reading matters more than quick guessing. On axomexam each chapter includes solved examples and practice sets with detailed bilingual explanations so that you can see exactly how a conclusion is derived from the given statements."],sections:[{h:"What the analytical and critical section demands",p:["Puzzle and arrangement questions test your ability to place people or objects according to a set of conditions. The statement-based chapters test your judgement of what is implied, assumed, strengthened or weakened by a given passage. Both require patience, and both become much easier once you learn to represent information in a simple diagram or table."]},{h:"Analytical and critical reasoning chapters covered on axomexam",list:["Seating Arrangement — linear, circular and square arrangements with mixed clues.","Complex Puzzles — floor, box, scheduling, month and category based puzzles.","Inequality — direct and coded inequalities with all possible conclusions.","Statement and Assumptions — identify the implicit assumption behind a statement.","Statement and Conclusions — decide which conclusion logically follows.","Statement and Arguments — judge the strength of arguments for and against.","Statement and Course of Action — choose the most practical response.","Cause and Effect — separate the cause from the effect.","Assertion and Reason — evaluate the link between an assertion and its reason.","Decision Making, Drawing Inferences and Data Sufficiency."]},{h:"Analytical and critical reasoning preparation strategy",list:["For arrangements and puzzles, draw the layout and mark fixed positions first, then the uncertain ones.","Learn the standard conclusion rules for inequality and syllogism and apply them mechanically.","For assumption and conclusion questions, separate what is stated from what is only implied.","Practise puzzles of increasing difficulty instead of jumping straight to complex sets.","Review the full solution even when your answer was correct, to confirm the reasoning.","Attempt one full puzzle set under a timer every day to build stamina."]},{h:"Common mistakes to avoid",list:["Adding real-world knowledge that is not part of the given passage.","Assuming a conclusion is valid when it is only probably true.","Making a single wrong placement early in a puzzle and then continuing with it.","Spending a large amount of time on one puzzle and losing easy marks elsewhere."]}],faqs:[{q:"Are puzzles and seating arrangement important for ADRE?",a:"Yes. Analytical reasoning, including seating arrangement and puzzles, carries good weight and also appears in the Assam Police and APSC papers."},{q:"How do I improve in statement and conclusion questions?",a:"Decide clearly what the statement guarantees. A conclusion that needs extra information beyond the statement is not valid."},{q:"What is the difference between assumption and conclusion?",a:"An assumption is an unstated idea the speaker takes for granted, while a conclusion is the logical result that follows from the given information."},{q:"How much time should I spend on one puzzle?",a:"If a puzzle is not opening up within about a minute and a half, mark the possibilities and move on. Return to it after finishing the easier questions."},{q:"Can I practise analytical reasoning in Assamese?",a:"Yes. All practice sets and explanations are bilingual, so you can study in Assamese or English as you prefer."},{q:"Is analytical reasoning practice free on axomexam?",a:"Yes. Every practice set, explanation and PDF note on axomexam.in is completely free with no login or subscription."}]},science:{title:"General Science Questions for ADRE, Assam Police and SSC | axomexam",meta:"Free general science practice for ADRE, Assam Police, APSC, SSC and Railway. Physics, Chemistry and Biology questions at Class 6 to 10 level with bilingual explanations.",lead:["General Science is one of the most predictable sections in Assam government recruitment exams. The questions come from Physics, Chemistry and Biology at roughly the Class 6 to 10 level, so a candidate who has revised the school textbooks carefully can score very well.","On axomexam the subject is divided into Physics, Chemistry and Biology, each with chapter-wise practice sets and explanations. The focus is on everyday science, definitions, units, simple applications and the health and environment facts that examiners repeat most often."],sections:[{h:"Which science questions are asked",p:["Questions usually test basic definitions, units of measurement, common chemical formulae, parts and functions of the human body, plant and animal classification, and everyday applications of physics and chemistry. Direct memory questions and simple numericals from physics make up a large part of the paper."]},{h:"Science chapters covered on axomexam",list:["Physics — motion, force, work and energy, gravitation, heat, light, sound, electricity and magnetism, and basic modern physics.","Chemistry — matter, atoms and molecules, the periodic table, acids and bases, metals and non-metals, and everyday chemistry.","Biology — the human body and its systems, nutrition and health, plants, cell biology, genetics, ecology and the environment."]},{h:"Most repeated science topics in Assam exams",list:["Units and measurements of physical quantities.","Human body systems, especially the digestive, circulatory and nervous systems.","Vitamins, their sources and deficiency diseases.","Common chemical formulae and everyday chemical reactions.","Scientific names, plant and animal classification.","Environment, pollution and ecological terms."]},{h:"General science preparation strategy",list:["Revise one chapter from the NCERT or standard textbook, then attempt its practice set immediately.","Make short notes of definitions, units and formulae — these are asked directly.","Memorise common abbreviations, vitamins and deficiency diseases in table form.","Practise physics numericals separately, since they need formula application.","Revise the diagrams of important systems and experiments.","Attempt a mixed science set every week to check retention."]},{h:"Common mistakes to avoid",list:["Skipping Biology as 'easy' and losing direct-mark questions.","Confusing units and symbols of similar physical quantities.","Studying from too many sources instead of mastering one standard textbook.","Ignoring everyday-science questions that are based on daily-life observations."]}],faqs:[{q:"What is the standard of science questions in ADRE and Assam Police?",a:"Most questions are at the Class 6 to 10 level. A careful revision of school textbooks covers the vast majority of the syllabus."},{q:"Which science subject is most important for Assam exams?",a:"All three carry weight, but Biology and everyday science appear most frequently, followed by Physics and Chemistry."},{q:"Do I need to memorise formulas for general science?",a:"Only a limited set — mainly units, simple physics formulae and common chemical equations. Most questions are direct and factual."},{q:"Can I study general science in Assamese?",a:"Yes. The practice sets and explanations on axomexam are bilingual and can be read in Assamese or English."},{q:"How should I revise science before the exam?",a:"Use short notes and tables for facts, units and formulae, and solve past-paper questions to see which facts repeat."},{q:"Is general science practice free on axomexam?",a:"Yes. All practice sets, explanations and PDF notes on axomexam.in are completely free with no login or subscription."}]},english:{title:"General English Grammar and Vocabulary for ADRE, Assam Police | axomexam",meta:"Practice general English for ADRE, Assam Police, APSC, SSC and Railway. Grammar, parts of speech, sentence structure, vocabulary, synonyms, antonyms, idioms and error spotting.",lead:["General English is a steady, low-risk scoring section in ADRE, Assam Police, APSC, SSC and Railway exams. It tests grammar, vocabulary and comprehension, and the syllabus is limited — which means regular revision quickly translates into marks.","On axomexam the subject is organised into grammar, parts of speech, sentence structure and vocabulary, with practice questions and clear explanations. The goal is to help you recognise the same rule in an exam question, even when it is worded differently."],sections:[{h:"What general English tests",p:["The section checks whether you can identify correct grammar in use, choose the right word for a blank, spot an error in a sentence, and understand the meaning of words and phrases. Direct questions on synonyms, antonyms, one-word substitution and idioms are common."]},{h:"English chapters covered on axomexam",list:["Grammar — tenses, articles, subject-verb agreement, active and passive voice, and direct and indirect speech.","Parts of Speech — nouns, pronouns, verbs, adjectives, adverbs, prepositions, conjunctions and interjections.","Sentence Structure — sentence types, phrases and clauses, sentence correction and paragraph ordering.","Vocabulary — synonyms, antonyms, one-word substitutions, idioms and phrases, and spelling."]},{h:"Most repeated English topics",list:["Subject-verb agreement and common error spotting.","Tenses and their correct usage.","Prepositions and articles.","Synonyms, antonyms and one-word substitutions.","Idioms and phrases with their meanings.","Fill in the blanks and cloze tests."]},{h:"General English preparation strategy",list:["Revise one grammar rule at a time and then solve twenty questions on it.","Read one short passage daily and note unfamiliar words with their meanings.","Learn five new words, five synonyms and three idioms every day.","Practise error-spotting by reading a sentence as a whole before choosing an option.","Revise the rules of articles, prepositions and subject-verb agreement most often.","Attempt a full English set weekly to track your accuracy."]},{h:"Common mistakes to avoid",list:["Choosing an option because it 'sounds correct' instead of applying the rule.","Ignoring articles and prepositions, which are asked every year.","Learning words without usage or example sentences.","Reading the entire comprehension passage before looking at the questions."]}],faqs:[{q:"Is general English easy to score in ADRE?",a:"Yes. The syllabus is limited and rule-based, so with steady revision most candidates can score well above average in this section."},{q:"Which grammar topics are most important?",a:"Tenses, subject-verb agreement, articles, prepositions, active and passive voice and direct and indirect speech are asked most often."},{q:"How can I improve my vocabulary quickly?",a:"Learn words in small daily sets with their usage, and revise synonyms, antonyms, one-word substitutions and idioms regularly."},{q:"Can I study English in Assamese on axomexam?",a:"The explanations are bilingual so that the rule is clear in both languages, and the questions follow the English exam pattern."},{q:"Is comprehension asked in these exams?",a:"Yes, many papers include a short reading-comprehension passage along with the direct grammar and vocabulary questions."},{q:"Is general English practice free on axomexam?",a:"Yes. Every practice set, explanation and PDF note on axomexam.in is completely free with no login or subscription."}]},articles:{title:"Study Articles and Notes for Assam Competitive Exams | axomexam",meta:"Read free high-quality study articles for ADRE, APSC, Assam Police, SSC and Railway exams. Long-form notes on general knowledge, mathematics, science, reasoning, English and computers.",lead:["Axomexam articles are long-form study pieces that explain a topic in depth and in simple language. They are written to build conceptual clarity before you attempt questions, which makes them ideal for beginning a new topic or revising one that keeps going wrong.","The collection spans general knowledge, mathematics, general science, reasoning ability, general English and computer awareness, so there is a suitable article whether you are strengthening a weak area or looking for a quick revision of a familiar one."],sections:[{h:"How to use the articles section",p:["Read the article once to understand the concept, then attempt the related practice set. Articles are deliberately kept simple and example-driven so that the idea stays with you when you face a similar question in the exam."]},{h:"Article categories available",list:["General Knowledge — Assam history, literature, geography, polity, economy and art and culture.","Mathematics — arithmetic, advanced math and data interpretation concepts explained step by step.","General Science — physics, chemistry and biology topics in everyday language.","Reasoning Ability — verbal, non-verbal and analytical reasoning techniques.","General English — grammar rules, vocabulary building and common error patterns.","Computer Awareness — fundamentals, software, MS Office, networking and cyber security."]},{h:"How articles help your exam preparation",list:["They explain the 'why' behind a rule, which helps you apply it to new questions.","They are ideal revision material in the final weeks before the exam.","They connect theory with solved examples from previous papers.","They build the reading habit needed for comprehension and general awareness."]},{h:"Tips to get the most from study articles",list:["Read with a pen and note down key points and formulas.","Attempt the linked practice set immediately after reading.","Revisit the article after a week to test your retention.","Use the bilingual view to strengthen terminology in both English and Assamese."]}],faqs:[{q:"What kind of articles are published on axomexam?",a:"Long-form, easy-reading study pieces on general knowledge, mathematics, science, reasoning, English and computer awareness, written for Assam competitive exams."},{q:"Are the articles useful for ADRE and APSC?",a:"Yes. The articles cover the concepts and facts that appear in ADRE, APSC CCE, Assam Police, SSC and Railway papers."},{q:"Should I read articles before or after practice questions?",a:"Read the article first to understand the concept, then attempt the linked practice set and review your mistakes."},{q:"Are the articles available in Assamese?",a:"The content is designed to support both Assamese and English readers, and the key terms are explained in both languages."},{q:"How often are new articles added?",a:"New articles are added regularly, so check the page again as you progress through your syllabus."},{q:"Is the articles section free to use?",a:"Yes. Every article and study resource on axomexam.in is completely free with no login or subscription."}]},math:{title:"Mathematics for ADRE, APSC and Assam Police Exams | axomexam",meta:"Free mathematics practice for ADRE, Assam Police, APSC, SSC and Railway. Arithmetic, advanced math, statistics and data interpretation with bilingual step-by-step solutions.",lead:["Mathematics, or quantitative aptitude, is one of the highest-scoring areas in ADRE, Assam Police, APSC, SSC and Railway exams. The subject rewards practice: the more patterns you have seen, the faster and more accurately you solve on exam day.","On axomexam mathematics is divided into arithmetic, advanced math, and statistics and data interpretation. Each section builds from the basics to exam-level questions so that you can strengthen one area at a time."],sections:[{h:"Why mathematics matters in Assam exams",p:["Numerical ability carries a large number of questions and is usually the section where well-prepared candidates pull ahead. Because the concepts are fixed and the patterns repeat, mathematics gives a better return on preparation time than most other subjects."]},{h:"Mathematics sections covered on axomexam",list:["Arithmetic — number system, percentage, ratio, profit and loss, average, time and work, time and distance, and simple and compound interest.","Advanced Math — algebra, geometry, trigonometry, number systems and higher-level problem solving.","Statistics and Data Interpretation — averages, tables, bar charts, pie charts and line graphs."]},{h:"Mathematics preparation strategy",list:["Master the basics of a chapter before moving to its advanced questions.","Learn and apply short tricks instead of solving every question the long way.","Practise with a timer to build the speed the exam demands.","Keep a formula notebook and revise it regularly.","Analyse every wrong answer to find whether the mistake was conceptual or careless.","Take a full maths mock test every week and track your accuracy."]},{h:"Common mistakes to avoid",list:["Attempting advanced questions without clear basics.","Ignoring data interpretation, which offers easy marks for careful readers.","Making calculation errors under time pressure because of skipped approximation practice.","Not practising enough variety of question types."]}],faqs:[{q:"Which mathematics topics are most important for ADRE?",a:"Arithmetic forms the core, especially percentage, ratio, average, profit and loss, time and work and time–speed–distance. Advanced math and data interpretation add the remaining marks."},{q:"Is advanced math needed for Assam Police and ADRE?",a:"Basic algebra and geometry are useful, while the emphasis stays on arithmetic. APSC and technical posts need a stronger grip on advanced math."},{q:"How can I increase my calculation speed?",a:"Memorise tables, squares, cubes and percentage-to-fraction values, and practise approximation techniques with timed sets."},{q:"How much time should I spend on mathematics daily?",a:"One to one-and-a-half hours of focused practice per day is enough when combined with regular error review and weekly mock tests."},{q:"Can I practise mathematics in Assamese?",a:"Yes. All practice sets and step-by-step explanations are bilingual and can be read in Assamese or English."},{q:"Is mathematics practice free on axomexam?",a:"Yes. Every practice set, explanation and PDF note on axomexam.in is completely free with no login or subscription."}]},reasoning:{title:"Reasoning Ability Questions for ADRE, APSC and Assam Police | axomexam",meta:"Free reasoning practice for ADRE, Assam Police, APSC, SSC and Railway. Verbal, non-verbal and analytical reasoning with step-by-step bilingual explanations and timed sets.",lead:["Reasoning ability tests logical and analytical thinking rather than memorised facts. It is divided into verbal reasoning, non-verbal reasoning and analytical and critical reasoning, and together they form a scoring section in ADRE, Assam Police, APSC, SSC and Railway exams.","Because speed and accuracy decide the score in reasoning, timed practice is essential. On axomexam each of the three branches has chapter-wise sets followed by detailed explanations, so you can train both the logic and the pace."],sections:[{h:"Why reasoning is a high-scoring section",p:["Reasoning questions follow fixed patterns that repeat across papers. Once a candidate learns the standard rules for series, coding, arrangements and statement-based questions, the section becomes fast and dependable. It also requires no additional study material beyond regular practice."]},{h:"Reasoning branches covered on axomexam",list:["Verbal Reasoning — analogy, classification, series, coding-decoding, blood relations, direction sense, ranking, syllogism and clock and calendar.","Non-Verbal Reasoning — figure series, mirror and water images, paper folding and cutting, embedded figures, figure matrix, counting of figures and cube and dice.","Analytical and Critical Reasoning — seating arrangement, puzzles, inequality, and statement-based chapters such as assumption, conclusion, argument and course of action."]},{h:"Reasoning preparation strategy",list:["Learn the rule for a chapter, then solve a set of at least twenty questions on it.","Draw diagrams for arrangements, blood relations and directions instead of solving mentally.","Practise mixed sets to get used to switching logic quickly.","Time every set so that speed improves along with accuracy.","Review wrong answers immediately and note the rule you missed.","Attempt a full reasoning mock test every week."]},{h:"Common mistakes to avoid",list:["Guessing the logic instead of checking it against every part of the question.","Getting stuck on a single puzzle while easier questions wait.","Ignoring non-verbal reasoning because it looks unfamiliar.","Not practising enough variety, so unfamiliar patterns feel difficult in the exam."]}],faqs:[{q:"How many reasoning questions come in ADRE and Assam Police?",a:"The reasoning section usually carries between 15 and 25 questions depending on the post and paper."},{q:"Which reasoning branch is most important?",a:"All three are asked, but verbal and analytical reasoning usually carry more questions than non-verbal reasoning."},{q:"How can I improve reasoning speed?",a:"Learn the standard rules and then practise timed sets. Drawing diagrams for arrangements and puzzles also saves a lot of time."},{q:"Is reasoning difficult for beginners?",a:"No. It is one of the most practice-friendly sections. With consistent daily practice, beginners improve quickly."},{q:"Can I prepare reasoning in Assamese?",a:"Yes. Questions and explanations are bilingual and you can switch between Assamese and English while reading."},{q:"Is reasoning practice free on axomexam?",a:"Yes. Every practice set, explanation and PDF note on axomexam.in is completely free with no login or subscription."}]},computer:{title:"Computer Awareness Questions for ADRE, Assam Police and APSC | axomexam",meta:"Free computer awareness practice for ADRE, Assam Police, APSC, SSC and Railway. Fundamentals, hardware, software, MS Office, networking, cyber security, DBMS and number system.",lead:["Computer awareness is one of the quickest sections to prepare and score in ADRE, Assam Police, APSC, DHS, DME, Gauhati High Court and other state recruitment exams. Most questions are direct and factual, so a short, focused revision can secure almost full marks.","On axomexam the subject is divided into fundamentals and hardware, software and operating systems, MS Office, networking and the internet, cyber security, and DBMS with number system and shortcuts. Each chapter links to a practice set with clear explanations."],sections:[{h:"What computer awareness covers",p:["The syllabus begins with the basics of computers, their generations, input and output devices and memory, and then moves to software, operating systems and application packages. Networking and the internet, cyber security and database concepts complete the section."]},{h:"Computer chapters covered on axomexam",list:["Computer Fundamentals and Hardware — generations, input and output devices, memory, storage and the CPU.","Software and Operating System — types of software, functions of an operating system, file management and common Windows and Linux features.","MS Office Suite — Word, Excel and PowerPoint, including menu options, shortcuts and formulas.","Networking and Internet — network types and topologies, IP addresses, protocols, browsers, email and internet services.","Cyber Security — viruses, malware, phishing, hacking, passwords, encryption and safe internet practices.","DBMS, Number System and Shortcuts — database basics, number system conversions and keyboard shortcuts."]},{h:"Most repeated computer topics in Assam exams",list:["Generations of computers and their characteristics.","Input, output and storage devices with examples.","Keyboard shortcuts for common operations.","Basic MS Word and MS Excel functions and formulas.","Full forms of common computer abbreviations.","Types of computer viruses and cyber safety tips."]},{h:"Computer awareness preparation strategy",list:["Make a one-page list of full forms and abbreviations and revise it daily.","Learn the keyboard shortcuts by actually using them on a computer.","Prepare a small table of input, output and storage devices.","Practise basic Excel formulas and Word menu options.","Revise number system conversions with a few examples each.","Attempt a chapter-wise set after studying each topic."]},{h:"Common mistakes to avoid",list:["Ignoring the topic because it seems easy, and then forgetting the full forms.","Mixing up similar terms such as RAM and ROM, or hardware and software.","Not practising shortcuts, which are asked directly every year.","Studying advanced topics while the basics remain unclear."]}],faqs:[{q:"Is computer awareness asked in ADRE and Assam Police?",a:"Yes. It is part of the general awareness section and is one of the easiest areas to score in, because most questions are direct and factual."},{q:"How much time is needed to prepare computer awareness?",a:"A focused revision of one or two weeks is usually enough, since the syllabus is small and mostly factual."},{q:"Which computer topics are most important?",a:"Fundamentals, hardware and software differences, MS Office shortcuts and formulas, networking basics and cyber security are asked most often."},{q:"Do I need a computer to prepare this section?",a:"A computer helps for shortcuts and MS Office, but the theory can be prepared from notes and practice questions on any device."},{q:"Can I study computer awareness in Assamese?",a:"Yes. The practice sets and explanations on axomexam are bilingual and can be read in Assamese or English."},{q:"Is computer awareness practice free on axomexam?",a:"Yes. Every practice set, explanation and PDF note on axomexam.in is completely free with no login or subscription."}]}},Js={arithmetic:{title:"ADRE, APSC আৰু অসম আৰক্ষীৰ বাবে গণিতৰ প্ৰশ্ন আৰু চুটি কৌশল | axomexam",meta:"ADRE 2.0, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱে পৰীক্ষাৰ বাবে বিনামূলীয়া গণিত অনুশীলন। শতাংশ, লাভ-ক্ষতি, অনুপাত, গড়, সময় আৰু কাম, SI আৰু CI — দ্বিভাষিক ব্যাখ্যাৰ সৈতে।",lead:["প্ৰায় প্ৰতিটো অসম চৰকাৰী নিযুক্তি পৰীক্ষাৰ পৰিমাণাত্মক যোগ্যতা শিতানৰ মূল ভেটি হৈছে গণিত। ADRE গ্ৰেড 3 আৰু গ্ৰেড 4, অসম আৰক্ষী কনষ্টেবল আৰু চাব-ইন্সপেক্টৰ, APSC CCE, DHS, DME, গুৱাহাটী উচ্চ ন্যায়ালয়, SSC আৰু ৰে'লৱেৰ প্ৰশ্নকাকতত একেই মূল গণিত অধ্যায়বোৰ পৰীক্ষা কৰা হয়, আৰু এই প্ৰশ্নবোৰেই প্ৰায়ে নিৰ্ধাৰণ কৰে এজন প্ৰাৰ্থীয়ে কাট-অফ পাৰ কৰিব নে নাই।","axomexam ত বিষয়টো অধ্যায় অনুসৰি সজোৱা হৈছে, যাতে আপুনি ধাপে ধাপে গতি আৰু শুদ্ধতা গঢ়ি তুলিব পাৰে। প্ৰতিটো বিষয় ইংৰাজী আৰু অসমীয়াত সমাধানৰ সৈতে অনুশীলন ছেটলৈ সংযুক্ত, যাতে আপুনি বেলেগ বেলেগ উত্তৰ মনত ৰখাৰ পৰিৱৰ্তে পৰীক্ষকে বিচৰা সঠিক পদ্ধতিটো শিকে।"],sections:[{h:"কিয় গণিতেই আপোনাৰ নম্বৰ নিৰ্ধাৰণ কৰে",p:["অসমৰ নিযুক্তি প্ৰশ্নকাকতত সংখ্যাগত ক্ষমতাই সাধাৰণতে 15ৰ পৰা 25 টা প্ৰশ্ন বহন কৰে আৰু সেই অংশৰ আটাইতকৈ ডাঙৰ ভাগটো গণিতেই। প্ৰশ্নবোৰ সূত্ৰভিত্তিক আৰু পুনৰাবৃত্তিমূলক, যাৰ অৰ্থ হ'ল এজন ভালদৰে অনুশীলন কৰা প্ৰাৰ্থীয়ে ইয়াক দ্ৰুতভাৱে সমাধান কৰি নিৰ্ভৰযোগ্যভাৱে নম্বৰ পাব পাৰে। ৰাজ্যিক আৰু কেন্দ্ৰীয় পৰীক্ষাত একেই অধ্যায়বোৰ পুনৰাবৃত্তি হয়, গতিকে গণিতৰ এটা ভাল প্ৰস্তুতিয়ে একেসময়তে কেইবাটাও পৰীক্ষাত লাভ দিয়ে।"]},{h:"axomexam ত সামৰি লোৱা গণিতৰ অধ্যায়বোৰ",list:["সংখ্যা পদ্ধতি আৰু সৰলীকৰণ — বিভাজ্যতাৰ নিয়ম, HCF, LCM, ভাগশেষ, কৰণী আৰু দ্ৰুত গণনা।","শতাংশ — বৃদ্ধি আৰু হ্ৰাস, ক্ৰমিক পৰিৱৰ্তন আৰু শতাংশভিত্তিক শব্দ সমস্যা।","অনুপাত আৰু সমানুপাত — প্ৰত্যক্ষ আৰু ব্যস্ত সমানুপাত আৰু ৰাশিৰ ভাগ।","লাভ, ক্ষতি আৰু ৰেহাই — ক্ৰয়মূল্য, বিক্ৰয়মূল্য, চিহ্নিত মূল্য, ক্ৰমিক ৰেহাই আৰু অসাধু ব্যৱসায়ীৰ সমস্যা।","গড় — সৰল গড়, ভাৰিত গড় আৰু গড় বয়স তথা গড় বেগৰ সমস্যা।","সময় আৰু কাম — দক্ষতা, কাম আৰু মজুৰি, আৰু নল আৰু চৌবাচ্চা।","সময়, বেগ আৰু দূৰত্ব — আপেক্ষিক বেগ, ৰে'লৰ সমস্যা, নাৱ আৰু সোঁত।","সৰল আৰু চক্ৰবৃদ্ধি সুত — কিস্তি, বৃদ্ধি আৰু অৱক্ষয়।","ক্ষেত্ৰমিতি — প্ৰামাণ্য আকৃতিৰ কালি, পৰিসীমা, আয়তন আৰু পৃষ্ঠকালি।","বয়স, ভাগীদাৰী আৰু মিশ্ৰণ তথা এ্যালিগেচনৰ সমস্যা।"]},{h:"ADRE আৰু অসম আৰক্ষীত সৰ্বাধিক পুনৰাবৃত্তি হোৱা অধ্যায়বোৰ",p:["বিগত প্ৰশ্নকাকতৰ ভিত্তিত তলৰ অধ্যায়বোৰ বাৰে বাৰে আহে আৰু ইয়াক অতিৰিক্তভাৱে পুনৰাবৃত্তি কৰা উচিত: শতাংশ, লাভ-ক্ষতি, অনুপাত আৰু সমানুপাত, গড়, সময় আৰু কাম, সময়-বেগ-দূৰত্ব, সৰল আৰু চক্ৰবৃদ্ধি সুত, আৰু ক্ষেত্ৰমিতি। যদি সময় কম, তেন্তে প্ৰথমে এই আঠটা আয়ত্ত কৰক।"]},{h:"অসম পৰীক্ষাৰ বাবে গণিত কেনেদৰে প্ৰস্তুতি কৰিব",list:["এটা অধ্যায়ৰ প্ৰশ্ন কৰাৰ আগতে তাৰ সূত্ৰ বা চুটি পদ্ধতি শিকক।","প্ৰতিদিনে প্ৰতিটো বিষয়ৰ 15ৰ পৰা 20 টা প্ৰশ্ন সমাধান কৰক আৰু ষ্টপৱাচ লৈ নিজৰ সময় জুখক।","এখন সূত্ৰৰ টোকাবহী ৰাখক আৰু প্ৰতিটো অনুশীলনৰ আগতে পাঁচ মিনিট পুনৰাবৃত্তি কৰক।","প্ৰতিটো ভুল উত্তৰৰ ব্যাখ্যা পঢ়ক আৰু ভুলৰ সঠিক কাৰণটো টুকি লওক।","তিনি দিনৰ পিছত একেই ছেট আকৌ চেষ্টা কৰক আৰু আপোনাৰ শুদ্ধতা বাঢ়িছে নে নাই পৰীক্ষা কৰক।","পৰীক্ষাৰ দিনৰ চাপৰ অভ্যাস কৰিবলৈ সপ্তাহে এটা সম্পূৰ্ণ সময়বদ্ধ মক টেষ্ট লওক।"]},{h:"যিবোৰ সাধাৰণ ভুল এৰাই চলিব লাগে",list:["খৰখেদাকৈ পঢ়ি 'কম' আৰু 'বেছি'ৰ দৰে মান ভুলকৈ পঢ়া।","একক এৰি দিয়া আৰু শতাংশক নিৰপেক্ষ সংখ্যাৰ সৈতে মিহলাই পেলোৱা।","চুটি কৌশল ব্যৱহাৰ নকৰি প্ৰতিটো প্ৰশ্ন দীঘল পদ্ধতিত সমাধান কৰা।","কঠিন যেন লাগে বুলি ক্ষেত্ৰমিতি এৰি দিয়া — ই আটাইতকৈ অনুমানযোগ্য অধ্যায়বোৰৰ এটা।"]}],faqs:[{q:"ADRE 2.0 ৰ বাবে কোনবোৰ গণিতৰ বিষয় আটাইতকৈ গুৰুত্বপূৰ্ণ?",a:"শতাংশ, লাভ-ক্ষতি, অনুপাত আৰু সমানুপাত, গড়, সময় আৰু কাম, সময়-বেগ-দূৰত্ব, সৰল আৰু চক্ৰবৃদ্ধি সুত আৰু ক্ষেত্ৰমিতিয়ে সৰ্বাধিক নম্বৰ বহন কৰে। কমকৈ সোধা অধ্যায়বোৰৰ আগতে এইবোৰ অনুশীলন কৰক।"},{q:"গণিতৰ গণনাত মই মোৰ গতি কেনেদৰে বঢ়াব পাৰোঁ?",a:"20 লৈকে নামতা, 30 লৈকে বৰ্গ আৰু শতাংশৰ পৰা ভগ্নাংশলৈ ৰূপান্তৰ ব্যৱহাৰ কৰক। টাইমাৰ লৈ অনুশীলন কৰক আৰু য'ত বিকল্পই অনুমতি দিয়ে ত'ত আসন্ন মান ব্যৱহাৰ কৰক।"},{q:"অসম আৰক্ষীৰ পৰীক্ষাত গণিত কঠিন নেকি?",a:"নহয়। অসম আৰক্ষীৰ গণিত মানক আৰ্হিৰ ওচৰতেই থাকে। নিয়মীয়া অনুশীলন আৰু সঠিক ভেটিৰ সৈতে বেছিভাগ প্ৰাৰ্থীয়ে সম্পূৰ্ণ শিতানটো আৰামেৰে কৰিব পাৰে।"},{q:"axomexam ত অসমীয়াত গণিত অনুশীলন কৰিব পাৰিম নেকি?",a:"হয়। প্ৰশ্ন আৰু ব্যাখ্যা দ্বিভাষিক। আপুনি যিকোনো সময়তে অসমীয়া আৰু ইংৰাজীৰ মাজত সলনি কৰিব পাৰে, যাৰ ফলত একেখিনি ধাৰণা দুয়ো ভাষাত দৃঢ় হয়।"},{q:"প্ৰতিদিনে গণিতক কিমান সময় দিয়া উচিত?",a:"বেছিভাগ প্ৰাৰ্থীৰ বাবে এঘণ্টাৰ পৰা দেৰ ঘণ্টা একাগ্ৰ অনুশীলন যথেষ্ট। প্ৰথম 20 মিনিট সূত্ৰত আৰু বাকীখিনি সময়বদ্ধ প্ৰশ্ন তথা ভুল পৰ্যালোচনাত খৰচ কৰক।"},{q:"axomexam ত গণিতৰ অনুশীলন বিনামূলীয়া নেকি?",a:"হয়। axomexam.in ৰ প্ৰতিটো অনুশীলন ছেট, ব্যাখ্যা আৰু PDF টোকা সম্পূৰ্ণ বিনামূলীয়া। কোনো লগইন, চাবস্ক্ৰিপচন বা গুপুত মাচুল নাই।"}]},"non-verbal-reasoning":{title:"ADRE আৰু APSC ৰ বাবে উত্তৰসহ অ-মৌখিক যুক্তি প্ৰশ্ন | axomexam",meta:"ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱে পৰীক্ষাৰ বাবে অ-মৌখিক যুক্তি অনুশীলন। চিত্ৰ শ্ৰেণী, দাপোন আৰু পানীৰ প্ৰতিবিম্ব, কাগজ ভাঁজ, অন্তৰ্নিহিত চিত্ৰ, চিত্ৰ মেট্ৰিক্স, ঘনক আৰু পাশা।",lead:["অ-মৌখিক যুক্তিয়ে জুখে আপুনি চিত্ৰ, আৰ্হি, আকৃতি আৰু স্থানিক বিন্যাসৰ দৰে দৃশ্যমান তথ্য কিমান দ্ৰুতভাৱে পঢ়িব পাৰে। ই ভাষা বা শব্দভাণ্ডাৰৰ ওপৰত নিৰ্ভৰ নকৰে, গতিকে নম্বৰ সম্পূৰ্ণৰূপে আপোনাৰ পৰ্যবেক্ষণ শক্তি আৰু অনুশীলনৰ ওপৰত নিৰ্ধাৰিত হয়।","এই শিতান ADRE, অসম আৰক্ষী, APSC CCE, SSC, ৰে'লৱে আৰু বহু অন্য নিযুক্তি পৰীক্ষাত আহে। axomexam ত প্ৰতিটো অধ্যায় স্পষ্ট দৃশ্যমান ব্যাখ্যাৰ সৈতে অনুশীলন ছেটলৈ সংযুক্ত, যাতে আপুনি প্ৰতিটো চিত্ৰৰ পিছৰ নিয়মটো দ্ৰুতভাৱে ধৰা পেলাবলৈ চকু প্ৰশিক্ষণ দিব পাৰে।"],sections:[{h:"অ-মৌখিক যুক্তিয়ে প্ৰকৃততে কি পৰীক্ষা কৰে",p:["প্ৰতিটো প্ৰশ্নই এটা ক্ৰম বা চিত্ৰৰ এটা গোট দেখুৱায় আৰু আপোনাক পৰৱৰ্তী চিত্ৰ, অদ্ভুত চিত্ৰ বা লুকাই থকা চিত্ৰ বিচাৰিবলৈ কয়। অন্তৰ্নিহিত নিয়মটোত ঘূৰ্ণন, প্ৰতিফলন, অংশ যোগ বা বাদ, ছাঁ দিয়া, বা উপাদানৰ গতি জড়িত থাকিব পাৰে। এবাৰ নিয়মটো চিনি পোৱাৰ পিছত উত্তৰটো প্ৰায় যান্ত্ৰিকভাৱে আহে — সেয়ে এই শিতানটো অতি উচ্চ-নম্বৰ হ'ব পাৰে।"]},{h:"axomexam ত সামৰি লোৱা অ-মৌখিক যুক্তিৰ অধ্যায়বোৰ",list:["চিত্ৰ শ্ৰেণী — ঘূৰ্ণন, বৃদ্ধি আৰু ছাঁ ট্ৰেক কৰি পৰৱৰ্তী চিত্ৰ বিচাৰক।","চিত্ৰ সাদৃশ্য — চিত্ৰৰ এযোৰৰ মাজৰ একেই সম্পৰ্ক প্ৰয়োগ কৰক।","চিত্ৰ শ্ৰেণীবিভাগ — গোটত নিমিলা চিত্ৰটো বাছনি কৰক।","দাপোনৰ প্ৰতিবিম্ব — উলম্ব দাপোন ৰেখাৰ ওপৰত চিত্ৰটো প্ৰতিফলিত কৰক।","পানীৰ প্ৰতিবিম্ব — অনুভূমিক পানী ৰেখাৰ ওপৰত চিত্ৰটো প্ৰতিফলিত কৰক।","কাগজ ভাঁজ আৰু কাগজ কটা — মেলি দিয়াৰ পিছত ফুটাৰ আৰ্হিটো কল্পনা কৰক।","অন্তৰ্নিহিত চিত্ৰ — ডাঙৰ চিত্ৰ এটাত লুকাই থকা সৰু চিত্ৰটো বিচাৰক।","অসম্পূৰ্ণ আৰ্হিৰ সম্পূৰ্ণতা — এটা আৰ্হিৰ নোহোৱা টুকুৰাটো চিনি পেলাওক।","চিত্ৰ মেট্ৰিক্স — চিত্ৰৰ মেট্ৰিক্স এটাৰ শাৰী আৰু স্তম্ভৰ যুক্তি অনুসৰণ কৰক।","চিত্ৰ গণনা — এটা জটিল চিত্ৰত ত্ৰিভুজ, বৰ্গ বা সৰল ৰেখা গণনা কৰক।","ঘনক আৰু পাশা — ৰঙ কৰা ঘনক, পাশাৰ নিয়ম আৰু বিপৰীত পৃষ্ঠৰ সমস্যা সমাধান কৰক।","নিয়ম চিনাক্তকৰণ আৰু আকৃতি নিৰ্মাণ।"]},{h:"অ-মৌখিক যুক্তি প্ৰস্তুতিৰ কৌশল",list:["প্ৰতিটো অধ্যায় চিত্ৰ নিজে আঁকি অনুশীলন কৰক; চকুৰ দৰেই হাতেও আৰ্হিটো শিকে।","শ্ৰেণীৰ প্ৰশ্নৰ বাবে এটা এটাকৈ ঘূৰ্ণন, উপাদানৰ সংখ্যা, ছাঁ আৰু প্ৰতিসমতা পৰীক্ষা কৰক।","ঘনক আৰু পাশাৰ প্ৰশ্নৰ বাবে পাশাৰ নিয়ম আৰু বিপৰীত পৃষ্ঠৰ কৌশল মনত ৰাখক।","প্ৰতিদিনে অন্ততঃ 20 টা চিত্ৰ সমাধান কৰক আৰু প্ৰতিটো ভুল উত্তৰৰ বাবে হেৰুওৱা নিয়মটো টুকি লওক।","প্ৰথম কেইটা দাপোন, পানী আৰু কাগজ ভাঁজৰ প্ৰশ্নৰ বাবে এখন দাপোন বা ভাঁজ কৰা কাগজ ব্যৱহাৰ কৰক।","দৃশ্যমান গতি গঢ়িবলৈ চিত্ৰভিত্তিক ছেট সময়বদ্ধ খণ্ডত চেষ্টা কৰক।"]},{h:"যিবোৰ সাধাৰণ ভুল এৰাই চলিব লাগে",list:["সকলো চিত্ৰৰ সৈতে পৰীক্ষা নকৰি প্ৰথম দুটা চিত্ৰৰ পৰা নিয়ম অনুমান কৰা।","ঘড়ীৰ কাঁটাৰ দিশ আৰু বিপৰীত দিশ লৈ খেলিমেলি কৰা।","বিন্দু, ৰেখা বা ছাঁ দিয়া অংশৰ সংখ্যাৰ হিচাপ হেৰুওৱা।","চিত্ৰ গণনাৰ প্ৰশ্নত খৰখেদা কৰা, যিবোৰত পদ্ধতিগতভাৱে বিন্দু-বিন্দু গননা প্ৰয়োজন।"]}],faqs:[{q:"অ-মৌখিক যুক্তি প্ৰস্তুতি কৰা কঠিন নেকি?",a:"নহয়। ই প্ৰতিভাতকৈ ধাৰাবাহিক অনুশীলনক পুৰস্কৃত কৰে। এবাৰ মানক নিয়মৰ প্ৰকাৰবোৰ শিকিলে বেছিভাগ প্ৰশ্ন দ্ৰুত আৰু যান্ত্ৰিক হৈ পৰে।"},{q:"ADRE আৰু অসম আৰক্ষীৰ বাবে কোনবোৰ অ-মৌখিক বিষয় আটাইতকৈ গুৰুত্বপূৰ্ণ?",a:"চিত্ৰ শ্ৰেণী, সাদৃশ্য, দাপোন আৰু পানীৰ প্ৰতিবিম্ব, কাগজ ভাঁজ আৰু কটা, অন্তৰ্নিহিত চিত্ৰ আৰু চিত্ৰ গণনা সৰ্বাধিক বাৰে সোধা হয়।"},{q:"ঘনক আৰু পাশাৰ প্ৰশ্ন দ্ৰুতভাৱে কেনেদৰে সমাধান কৰিম?",a:"সংলগ্ন আৰু বিপৰীত পৃষ্ঠৰ বাবে পাশাৰ নিয়ম আৰু ৰঙ কৰা ঘনকৰ বাবে গণনাৰ নিয়ম শিকক। এই দুটা পদ্ধতিৰে বেছিভাগ প্ৰশ্ন কেইছেকেণ্ডতে সমাধান কৰিব পাৰি।"},{q:"মই অসমীয়াত অ-মৌখিক যুক্তি অনুশীলন কৰিব পাৰিম নেকি?",a:"হয়। অনুশীলন ছেট আৰু ব্যাখ্যা দ্বিভাষিক, গতিকে আপুনি অসমীয়া বা ইংৰাজীত পঢ়িব পাৰে আৰু যেতিয়া বিচাৰে সলনি কৰিব পাৰে।"},{q:"অ-মৌখিক যুক্তিৰ বাবে দৈনিক কিমান অনুশীলন প্ৰয়োজন?",a:"প্ৰতিদিনে বিশৰ পৰা ত্ৰিশটা চিত্ৰ যথেষ্ট। দৃশ্যমান যুক্তিৰ বাবে নিয়মীয়া চুটি অৱস্থান মাজে মাজে দীঘল অৱস্থানতকৈ ভাল কাম কৰে।"},{q:"axomexam ত অ-মৌখিক যুক্তিৰ অনুশীলন বিনামূলীয়া নেকি?",a:"হয়। axomexam.in ৰ প্ৰতিটো অনুশীলন ছেট, ব্যাখ্যা আৰু PDF টোকা সম্পূৰ্ণ বিনামূলীয়া, কোনো লগইন বা চাবস্ক্ৰিপচন নাই।"}]},"verbal-reasoning":{title:"ADRE, APSC আৰু অসম আৰক্ষীৰ বাবে মৌখিক যুক্তি প্ৰশ্ন আৰু অনুশীলন | axomexam",meta:"ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱেৰ বাবে বিনামূলীয়া মৌখিক যুক্তি অনুশীলন। সাদৃশ্য, সংকেত-অৱগুঞ্জন, ৰক্তসম্পৰ্ক, দিশ অনুভৱ, শ্ৰেণী, ন্যায়বাক্য আৰু ঘড়ী-পঞ্জিকা।",lead:["মৌখিক যুক্তিয়ে পৰীক্ষা কৰে আপুনি শব্দ, সংখ্যা আৰু আখৰৰ আৰ্হি কিমান ভালদৰে বিচাৰি পায় আৰু এটা বিবৃতিৰ সংহতি কিমান যুক্তিসংগতভাৱে অনুসৰণ কৰিব পাৰে। যুক্তিৰ শিতানৰ আটাইতকৈ নিৰ্ভৰযোগ্য নম্বৰ দিয়া ক্ষেত্ৰবোৰৰ এটা, কাৰণ আৰ্হিবোৰ বছৰৰ পিছত বছৰ পুনৰাবৃত্তি হয়।","এই পৃষ্ঠাই ADRE, অসম আৰক্ষী, APSC CCE, SSC আৰু ৰে'লৱে পৰীক্ষাৰ বাবে সম্পূৰ্ণ মৌখিক যুক্তিৰ পাঠ্যক্ৰম সামৰি লয়। প্ৰতিটো অধ্যায় ধাপে ধাপে দ্বিভাষিক ব্যাখ্যাৰ সৈতে অনুশীলন ছেটলৈ সংযুক্ত, যাতে আপুনি প্ৰতিটো উত্তৰৰ পিছৰ যুক্তিটো বুজি পায়।"],sections:[{h:"কিয় মৌখিক যুক্তি উচ্চ-নম্বৰ",p:["বেছিভাগ মৌখিক যুক্তি প্ৰশ্নই এক নিৰ্দিষ্ট নিয়মৰ গোট অনুসৰণ কৰে — বিগত প্ৰশ্নকাকতত অহা একেই যুক্তি। বিশেষকৈ সংকেত-অৱগুঞ্জন, ৰক্তসম্পৰ্ক, দিশ অনুভৱ আৰু শ্ৰেণী মুষ্টিমেয় কৌশলৰে আয়ত্ত কৰিব পাৰি। এবাৰ নিয়মবোৰ স্পষ্ট হ'লে এই প্ৰশ্নবোৰে কম সময় লয় আৰু কেতিয়াও ভুল নহয়।"]},{h:"axomexam ত সামৰি লোৱা মৌখিক যুক্তিৰ অধ্যায়বোৰ",list:["সাদৃশ্য — শব্দ বা সংখ্যাৰ এযোৰৰ মাজৰ সম্পৰ্ক চিনি পেলাওক।","শ্ৰেণীবিভাগ আৰু অদ্ভুত এটাক বাছনি কৰা — গোটত নিমিলা বস্তুটো বিচাৰক।","সংখ্যা শ্ৰেণী, বৰ্ণমালা শ্ৰেণী আৰু বৰ্ণ-সংখ্যা শ্ৰেণী।","সংকেত-অৱগুঞ্জন — আখৰ, সংখ্যা আৰু সংকেতভিত্তিক সংকেতৰ নিয়ম।","ৰক্তসম্পৰ্ক — পৰিয়াল বৃক্ষ, প্ৰজন্ম আৰু সংকেতযুক্ত সম্পৰ্ক।","দিশ আৰু দূৰত্ব পৰীক্ষা — গতি ট্ৰেক কৰক আৰু চূড়ান্ত দিশ বিচাৰক।","ক্ৰম আৰু স্থান — উচ্চতা, বয়স, নম্বৰ বা অৱস্থান অনুসৰি মানুহ সজাওক।","বৰ্ণমালা পৰীক্ষা আৰু শব্দ গঠন।","যুক্তিসংগত ভেন ডায়াগ্ৰাম — গোটৰ মাজৰ সঠিক সম্পৰ্ক নিৰ্ণয় কৰক।","ন্যায়বাক্য — দিয়া বিবৃতিবোৰৰ পৰা বৈধ সিদ্ধান্ত উলিয়াওক।","ঘড়ী আৰু পঞ্জিকা — কোণ, কাঁটা, অদ্ভুত দিন আৰু সপ্তাহৰ দিনৰ সমস্যা।","গাণিতিক কাৰ্য, তথ্য পৰ্যাপ্ততা আৰু ইনপুট-আউটপুট।"]},{h:"মৌখিক যুক্তি প্ৰস্তুতিৰ কৌশল",list:["প্ৰতিটো অধ্যায়ৰ মানক নিয়ম শিকক, তাৰ পিছত সেই অধ্যায়ৰ পঞ্চাশটা প্ৰশ্ন সমাধান কৰক।","শ্ৰেণীৰ বাবে সদায় ক্ৰমে পাৰ্থক্য, অনুপাত, বৰ্গ, ঘনক আৰু পৰ্যায়ক্ৰমে সলনি হোৱা আৰ্হি পৰীক্ষা কৰক।","ৰক্তসম্পৰ্ক আৰু দিশৰ প্ৰশ্ন মনত সমাধান নকৰি কাগজত আঁকক।","ভেন ডায়াগ্ৰামৰ সংযোগ আৰু পঞ্জিকাৰ প্ৰশ্নৰ বাবে অদ্ভুত দিনৰ তালিকা মনত ৰাখক।","য'ত অনুমান কৰিছে তেনে প্ৰতিটো প্ৰশ্নৰ এখন লগ ৰাখক আৰু পৰীক্ষাৰ আগতে পুনৰাবৃত্তি কৰক।","মিশ্ৰ ছেট অনুশীলন কৰক, যাতে সময়ৰ চাপত যুক্তি দ্ৰুতভাৱে সলনি কৰিবলৈ শিকে।"]},{h:"যিবোৰ সাধাৰণ ভুল এৰাই চলিব লাগে",list:["প্ৰশ্নটো মন কৰি নপঢ়া — এটা শব্দ সলনি হ'লে গোটেই যুক্তিটো সলনি হ'ব পাৰে।","বিশেষকৈ ন্যায়বাক্যত নিদিয়া অতিৰিক্ত তথ্য ধৰি লোৱা।","দিশ অনুভৱৰ প্ৰশ্নত গতিৰ দিশ ওলোটাই পেলোৱা।","এটা ধাঁধাত বেছি সময় খৰচ কৰা, পিছত ঘূৰি অহাৰ পৰিৱৰ্তে।"]}],faqs:[{q:"ADRE ৰ বাবে কোনবোৰ মৌখিক যুক্তিৰ বিষয় আটাইতকৈ গুৰুত্বপূৰ্ণ?",a:"সংকেত-অৱগুঞ্জন, ৰক্তসম্পৰ্ক, দিশ অনুভৱ, শ্ৰেণী, সাদৃশ্য আৰু শ্ৰেণীবিভাগ ADRE আৰু অসম আৰক্ষীৰ প্ৰশ্নকাকতত সৰ্বাধিক বাৰে সোধা হয়।"},{q:"মৌখিক যুক্তি অ-মৌখিক যুক্তিতকৈ সহজ নেকি?",a:"বহু প্ৰাৰ্থীয়ে মৌখিক যুক্তিক সহজ পায় কাৰণ নিয়মবোৰ স্পষ্টভাৱে নিৰ্ধাৰিত। ব্যক্তিগত শক্তি বেলেগ বেলেগ, গতিকে দুয়োটা অনুশীলন কৰি দেখক আপুনি ক'ত দ্ৰুত নম্বৰ পায়।"},{q:"সংকেত-অৱগুঞ্জনৰ প্ৰশ্ন দ্ৰুতভাৱে কেনেদৰে সমাধান কৰিম?",a:"দিয়া শব্দটো তাৰ সংকেতৰ সৈতে তুলনা কৰক আৰু আখৰ তথা সংখ্যাৰ অৱস্থানৰ পৰিৱৰ্তন মন কৰক। এবাৰ পৰিৱৰ্তনটো চিনি পোৱাৰ পিছত নতুন শব্দত প্ৰয়োগ কৰক।"},{q:"মই অসমীয়াত মৌখিক যুক্তি প্ৰস্তুতি কৰিব পাৰিম নেকি?",a:"হয়। প্ৰশ্ন আৰু ব্যাখ্যা অসমীয়া আৰু ইংৰাজী দুয়ো ভাষাত উপলব্ধ, আৰু পঢ়ি থাকোঁতে আপুনি ভাষা সলনি কৰিব পাৰে।"},{q:"প্ৰতিদিনে কিমান যুক্তিৰ প্ৰশ্ন সমাধান কৰা উচিত?",a:"দুই বা তিনি অধ্যায়ৰ পঞ্চাশৰ পৰা ষাঠিটা প্ৰশ্ন এটা সুস্থ দৈনিক লক্ষ্য, লগতে প্ৰতিটো ভুলৰ পৰ্যালোচনা।"},{q:"axomexam ত মৌখিক যুক্তিৰ অনুশীলন বিনামূলীয়া নেকি?",a:"হয়। axomexam.in ৰ প্ৰতিটো অনুশীলন ছেট, ব্যাখ্যা আৰু PDF টোকা সম্পূৰ্ণ বিনামূলীয়া, কোনো লগইন বা চাবস্ক্ৰিপচন নাই।"}]},"analytical-critical-reasoning":{title:"ADRE আৰু APSC ৰ বাবে বিশ্লেষণাত্মক আৰু সমালোচনাত্মক যুক্তি অনুশীলন | axomexam",meta:"ADRE, APSC, অসম আৰক্ষী, SSC আৰু ৰে'লৱেৰ বাবে বিশ্লেষণাত্মক আৰু সমালোচনাত্মক যুক্তি অনুশীলন। আসন বিন্যাস, ধাঁধা, বিবৃতি আৰু ধাৰণা, সিদ্ধান্ত, দাবী আৰু কাৰণ।",lead:["বিশ্লেষণাত্মক আৰু সমালোচনাত্মক যুক্তিয়ে জুখে আপুনি তথ্য কিমান ভালদৰে সজাই ৰাখিব পাৰে আৰু তৰ্ক কিমান ভালদৰে বিচাৰ কৰিব পাৰে। ইয়াত আসন বিন্যাস, জটিল ধাঁধা, সংকেতযুক্ত অসমতা, আৰু ধাৰণা, সিদ্ধান্ত, তৰ্ক আৰু কাৰ্যপন্থাৰ দৰে বিবৃতিভিত্তিক অধ্যায়বোৰ সামৰি লোৱা হয়।","যুক্তিৰ এই অংশটোৱেই সেই ঠাই য'ত খৰখেদাকৈ অনুমান কৰাতকৈ সাৱধানে পঢ়াটো বেছি গুৰুত্বপূৰ্ণ। axomexam ত প্ৰতিটো অধ্যায়ত সমাধান কৰা উদাহৰণ আৰু বিশদ দ্বিভাষিক ব্যাখ্যাৰ সৈতে অনুশীলন ছেট আছে, যাতে দিয়া বিবৃতিবোৰৰ পৰা এটা সিদ্ধান্ত কেনেদৰে ওলায় আপুনি সঠিকভাৱে দেখিব পাৰে।"],sections:[{h:"বিশ্লেষণাত্মক আৰু সমালোচনাত্মক শিতানে কি বিচাৰে",p:["ধাঁধা আৰু বিন্যাসৰ প্ৰশ্নই চৰ্তৰ এটা গোট অনুসৰি মানুহ বা বস্তু ৰাখিবলৈ আপোনাৰ ক্ষমতা পৰীক্ষা কৰে। বিবৃতিভিত্তিক অধ্যায়বোৰে কি বুজোৱা হৈছে, কি ধৰি লোৱা হৈছে, কি শক্তিশালী বা দুৰ্বল কৰা হৈছে সেই বিষয়ে আপোনাৰ বিচাৰ পৰীক্ষা কৰে।"]},{h:"axomexam ত সামৰি লোৱা বিশ্লেষণাত্মক যুক্তিৰ অধ্যায়বোৰ",list:["আসন বিন্যাস — ৰৈখিক, বৃত্তাকাৰ আৰু জটিল শাৰী বিন্যাস।","ধাঁধা — বিষয়ভিত্তিক বিন্যাস, গোট আৰু দিন-ভিত্তিক ধাঁধা।","সংকেতযুক্ত অসমতা আৰু গাণিতিক অসমতা।","বিবৃতি আৰু ধাৰণা — লুকাই থকা ধাৰণাটো চিনি পেলাওক।","বিবৃতি আৰু সিদ্ধান্ত, বিবৃতি আৰু কাৰ্যপন্থা।","তৰ্ক — শক্তিশালী আৰু দুৰ্বল তৰ্ক চিনাক্ত কৰক।","কাৰণ আৰু প্ৰভাৱ, আৰু উপযুক্ত যুক্তি।"]},{h:"বিশ্লেষণাত্মক যুক্তি প্ৰস্তুতিৰ কৌশল",list:["প্ৰতিটো ধাঁধাৰ চৰ্তবোৰ তালিকাত লিখি চিত্ৰ বা টেবুল হিচাপে সজাওক।","সম্ভাৱ্য অৱস্থানবোৰ বাদ দি আগবাঢ়ক, যাতে এটা সঠিক বিন্যাসত উপনীত হয়।","বিবৃতিভিত্তিক প্ৰশ্নৰ বাবে প্ৰদত্ত তথ্যৰ বাহিৰে আন একো ধৰি নল'ব।","তৰ্কৰ প্ৰশ্নত দাবীটো আৰু তাৰ কাৰণ সুকীয়াকৈ চিনি পেলাওক।","প্ৰতিদিনে এটা জটিল ধাঁধা সময়বদ্ধভাৱে সমাধান কৰক।","ভুল উত্তৰবোৰ বিশ্লেষণ কৰি কি চৰ্ত হেৰুওৱা হ'ল চিনি পেলাওক।"]},{h:"যিবোৰ সাধাৰণ ভুল এৰাই চলিব লাগে",list:["চৰ্তবোৰ মনত ৰাখি সমাধান কৰাৰ পৰিৱৰ্তে প্ৰথম অৱস্থানতে অনুমান কৰা।","বিবৃতিভিত্তিক প্ৰশ্নত নিদিয়া তথ্য ধৰি লোৱা।","ধাঁধাৰ এটা অংশ পাহৰি গৈ ভুল বিন্যাসত উপনীত হোৱা।","এটা কঠিন ধাঁধাত বেছি সময় খৰচ কৰি সহজ প্ৰশ্ন এৰি দিয়া।"]}],faqs:[{q:"বিশ্লেষণাত্মক যুক্তি কঠিন নেকি?",a:"ই ধৈৰ্য আৰু পদ্ধতিগত চিন্তাৰ ওপৰত নিৰ্ভৰ কৰে। নিয়মীয়া অনুশীলনৰ সৈতে ই যুক্তিৰ শিতানৰ এটা নিৰ্ভৰযোগ্য নম্বৰৰ উৎস হৈ পৰে।"},{q:"ADRE আৰু APSC ৰ বাবে কোনবোৰ বিশ্লেষণাত্মক বিষয় আটাইতকৈ গুৰুত্বপূৰ্ণ?",a:"আসন বিন্যাস, ধাঁধা, সংকেতযুক্ত অসমতা, বিবৃতি-সিদ্ধান্ত আৰু তৰ্ক সৰ্বাধিক বাৰে সোধা হয়।"},{q:"ধাঁধাৰ প্ৰশ্ন দ্ৰুতভাৱে কেনেদৰে সমাধান কৰিম?",a:"চৰ্তবোৰ এটা টেবুলত লিখক আৰু প্ৰতিটো সম্ভাৱনা বাদ দি আগবাঢ়ক। এটা বা দুটা সম্ভাৱনা আঁচি ল'লে বাকীখিনি সহজে ওলায়।"},{q:"মই অসমীয়াত বিশ্লেষণাত্মক যুক্তি প্ৰস্তুতি কৰিব পাৰিম নেকি?",a:"হয়। প্ৰশ্ন আৰু ব্যাখ্যা দ্বিভাষিক, গতিকে আপুনি অসমীয়া বা ইংৰাজীত পঢ়িব পাৰে।"},{q:"দৈনিক কিমান সময় দিয়া উচিত?",a:"দিনে এঘণ্টা ধাঁধা আৰু বিবৃতিভিত্তিক প্ৰশ্নত দিয়া উচিত, লগতে প্ৰতিটো ভুলৰ পৰ্যালোচনা।"},{q:"axomexam ত বিশ্লেষণাত্মক যুক্তিৰ অনুশীলন বিনামূলীয়া নেকি?",a:"হয়। axomexam.in ৰ প্ৰতিটো অনুশীলন ছেট, ব্যাখ্যা আৰু PDF টোকা সম্পূৰ্ণ বিনামূলীয়া, কোনো লগইন বা চাবস্ক্ৰিপচন নাই।"}]},science:{title:"ADRE, APSC আৰু অসম আৰক্ষীৰ বাবে সাধাৰণ বিজ্ঞান প্ৰশ্ন | axomexam",meta:"ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱে পৰীক্ষাৰ বাবে বিনামূলীয়া সাধাৰণ বিজ্ঞান অনুশীলন। পদাৰ্থ বিজ্ঞান, ৰসায়ন, জীৱ বিজ্ঞান আৰু পৰিৱেশ — দ্বিভাষিক ব্যাখ্যাৰ সৈতে।",lead:["সাধাৰণ বিজ্ঞান ADRE, অসম আৰক্ষী, APSC, SSC, ৰে'লৱে আৰু প্ৰায় প্ৰতিটো অসম ৰাজ্যিক নিযুক্তি পৰীক্ষাৰ সাধাৰণ জ্ঞান শিতানৰ এটা নিশ্চিত অংশ। প্ৰশ্নবোৰ সাধাৰণতে ধাৰণাভিত্তিক আৰু দৈনন্দিন জীৱনৰ সৈতে জড়িত, গতিকে সঠিক প্ৰস্তুতিৰ সৈতে এই শিতানৰ নম্বৰ সহজে লাভ কৰিব পাৰি।","axomexam ত বিষয়টো পদাৰ্থ বিজ্ঞান, ৰসায়ন, জীৱ বিজ্ঞান আৰু পৰিৱেশ বিজ্ঞানত বিভক্ত। প্ৰতিটো অধ্যায়ৰ প্ৰশ্নৰ সৈতে স্পষ্ট দ্বিভাষিক ব্যাখ্যা আছে, যাতে আপুনি কেৱল উত্তৰ মনত নৰখি ধাৰণাটোও বুজি পায়।"],sections:[{h:"কিয় সাধাৰণ বিজ্ঞান গুৰুত্বপূৰ্ণ",p:["অসমৰ নিযুক্তি পৰীক্ষাত সাধাৰণ বিজ্ঞানৰ প্ৰশ্নই সাধাৰণ জ্ঞান শিতানৰ এটা উল্লেখযোগ্য অংশ গঠন কৰে। প্ৰশ্নবোৰ সাধাৰণতে দৈনন্দিন পৰিঘটনা, স্বাস্থ্য, খাদ্য, শক্তি আৰু পৰিৱেশৰ ওপৰত আধাৰিত, গতিকে সাধাৰণ বুজবুজৰ সৈতে বেছিভাগ প্ৰশ্নৰ উত্তৰ দিব পাৰি।"]},{h:"axomexam ত সামৰি লোৱা বিজ্ঞানৰ অধ্যায়বোৰ",list:["পদাৰ্থ বিজ্ঞান — গতি, বল, শক্তি, কাম, তাপ, পোহৰ, শব্দ আৰু বিদ্যুৎ।","ৰসায়ন — পদাৰ্থৰ প্ৰকাৰ, পৰমাণু, অণু, মৌল, যৌগ, মিশ্ৰণ আৰু দৈনন্দিন ৰসায়ন।","জীৱ বিজ্ঞান — কোষ, উদ্ভিদ, প্ৰাণী, মানৱ শৰীৰ, ৰোগ আৰু পুষ্টি।","পৰিৱেশ বিজ্ঞান — পৰিৱেশ তন্ত্ৰ, প্ৰদূষণ, জৈৱ বৈচিত্ৰ্য আৰু সংৰক্ষণ।","বৈজ্ঞানিক যন্ত্ৰ আৰু একক, আৰু আৱিষ্কাৰ তথা আৱিষ্কাৰক।"]},{h:"অসম পৰীক্ষাত সৰ্বাধিক পুনৰাবৃত্তি হোৱা বিজ্ঞানৰ বিষয়",list:["মানৱ শৰীৰৰ অংগ আৰু তন্ত্ৰ।","ৰোগ আৰু সিহঁতৰ কাৰণ তথা প্ৰতিষেধক।","পুষ্টি, ভিটামিন আৰু সিহঁতৰ অভাৱজনিত ৰোগ।","বিদ্যুৎ আৰু চুম্বকত্বৰ মূল ধাৰণা।","দৈনন্দিন জীৱনত ব্যৱহৃত ৰাসায়নিক যৌগ।","প্ৰদূষণৰ প্ৰকাৰ আৰু ইয়াৰ প্ৰভাৱ।"]},{h:"বিজ্ঞান প্ৰস্তুতিৰ কৌশল",list:["প্ৰতিটো ধাৰণা দৈনন্দিন জীৱনৰ উদাহৰণৰ সৈতে সংযোগ কৰক।","গুৰুত্বপূৰ্ণ সূত্ৰ, একক আৰু প্ৰতীকৰ এখন চুটি টোকা প্ৰস্তুত কৰক।","ভিটামিন, ৰোগ আৰু যন্ত্ৰৰ তালিকা টেবুল হিচাপে বনাই পুনৰাবৃত্তি কৰক।","প্ৰতিদিনে এটা অধ্যায়ৰ প্ৰশ্ন অনুশীলন কৰক।","ভুল উত্তৰবোৰৰ কাৰণ বিশ্লেষণ কৰক।","সাপ্তাহিকভাৱে এটা মিশ্ৰ ছেট চেষ্টা কৰক।"]},{h:"যিবোৰ সাধাৰণ ভুল এৰাই চলিব লাগে",list:["একক আৰু জোখ-মাখৰ প্ৰতি মন নিদিয়া।","পদাৰ্থ বিজ্ঞান, ৰসায়ন আৰু জীৱ বিজ্ঞানৰ ধাৰণা মিহলাই পেলোৱা।","কেৱল তথ্য মনত ৰখা, ধাৰণাটো নুবুজা।","দৈনন্দিন বিজ্ঞানৰ প্ৰশ্নক হেয়জ্ঞান কৰা — এইবোৰেই সৰ্বাধিক বাৰে আহে।"]}],faqs:[{q:"ADRE আৰু অসম আৰক্ষীত সাধাৰণ বিজ্ঞান কিমান গুৰুত্বপূৰ্ণ?",a:"সাধাৰণ জ্ঞান শিতানৰ এটা উল্লেখযোগ্য অংশ সাধাৰণ বিজ্ঞানৰ, আৰু ই সহজে নম্বৰ দিয়া ক্ষেত্ৰবোৰৰ এটা।"},{q:"বিজ্ঞানৰ বাবে কোনবোৰ বিষয় আটাইতকৈ গুৰুত্বপূৰ্ণ?",a:"মানৱ শৰীৰ, পুষ্টি আৰু ভিটামিন, ৰোগ, বিদ্যুৎৰ মূল ধাৰণা আৰু প্ৰদূৰ্ণ সৰ্বাধিক বাৰে সোধা হয়।"},{q:"বিজ্ঞান প্ৰস্তুতি কৰিবলৈ কিমান সময় লাগে?",a:"সঠিক ধাৰণাৰ সৈতে দুইৰ পৰা তিনিটা সপ্তাহৰ নিয়মীয়া পুনৰাবৃত্তি বেছিভাগ প্ৰাৰ্থীৰ বাবে যথেষ্ট।"},{q:"মই অসমীয়াত বিজ্ঞান পঢ়িব পাৰিম নেকি?",a:"হয়। প্ৰশ্ন আৰু ব্যাখ্যা দ্বিভাষিক, গতিকে আপুনি অসমীয়া বা ইংৰাজীত পঢ়িব পাৰে।"},{q:"ৰসায়নৰ বাবে পৃথক প্ৰস্তুতি প্ৰয়োজন নেকি?",a:"পৃথকভাৱে বেছি নহয়, কিন্তু দৈনন্দিন ৰসায়ন আৰু মূল মৌল তথা যৌগবোৰ ভালদৰে জনাটো প্ৰয়োজন।"},{q:"axomexam ত বিজ্ঞানৰ অনুশীলন বিনামূলীয়া নেকি?",a:"হয়। axomexam.in ৰ প্ৰতিটো অনুশীলন ছেট, ব্যাখ্যা আৰু PDF টোকা সম্পূৰ্ণ বিনামূলীয়া, কোনো লগইন বা চাবস্ক্ৰিপচন নাই।"}]},english:{title:"ADRE, অসম আৰক্ষী আৰু APSC ৰ বাবে সাধাৰণ ইংৰাজী | axomexam",meta:"ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱেৰ বাবে বিনামূলীয়া সাধাৰণ ইংৰাজী অনুশীলন। ব্যাকৰণ, শব্দভাণ্ডাৰ, বাক্য গঠন আৰু বোধগম্যতা — দ্বিভাষিক ব্যাখ্যাৰ সৈতে।",lead:["সাধাৰণ ইংৰাজী ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱে পৰীক্ষাত এটা স্থিৰ আৰু কম-ঝুঁকিৰ নম্বৰ দিয়া শিতান। ইয়াত ব্যাকৰণ, শব্দভাণ্ডাৰ আৰু বোধগম্যতা পৰীক্ষা কৰা হয়, আৰু নিয়মবোৰ জনাৰ সৈতে এই শিতানৰ নম্বৰ সহজে লাভ কৰিব পাৰি।","axomexam ত বিষয়টো ব্যাকৰণ, বক্তৃতাৰ অংশ, বাক্য গঠন আৰু শব্দভাণ্ডাৰত সজোৱা হৈছে, অনুশীলন প্ৰশ্ন আৰু স্পষ্ট ব্যাখ্যাৰ সৈতে।"],sections:[{h:"সাধাৰণ ইংৰাজীয়ে কি পৰীক্ষা কৰে",p:["এই শিতানে পৰীক্ষা কৰে আপুনি ব্যৱহাৰত থকা সঠিক ব্যাকৰণ চিনি পায় নেকি, খালী ঠাইত সঠিক শব্দ বাছনি কৰিব পাৰে নেকি, বাক্যত ভুল ধৰা পেলাব পাৰে নেকি, আৰু এটা অনুচ্ছেদৰ অৰ্থ বুজিব পাৰে নেকি।"]},{h:"axomexam ত সামৰি লোৱা ইংৰাজীৰ অধ্যায়বোৰ",list:["ব্যাকৰণ — কাল, articles, কৰ্তা-ক্ৰিয়াৰ মিল, কৰ্তৃবাচ্য আৰু কৰ্মবাচ্য, আৰু প্ৰত্যক্ষ তথা পৰোক্ষ উক্তি।","বক্তৃতাৰ অংশ — বিশেষ্য, সৰ্বনাম, ক্ৰিয়া, বিশেষণ, ক্ৰিয়া বিশেষণ, পূৰ্বসৰ্গ, সংযোজক আৰু আবেগসূচক।","বাক্য গঠন — বাক্যৰ প্ৰকাৰ, বাক্যাংশ আৰু উপবাক্য, বাক্য সংশোধন আৰু অনুচ্ছেদ ক্ৰম।","শব্দভাণ্ডাৰ — সমাৰ্থক, বিপৰীত, এক-শব্দ প্ৰতিস্থাপন, বাগধাৰা আৰু বানান।"]},{h:"সৰ্বাধিক পুনৰাবৃত্তি হোৱা ইংৰাজীৰ বিষয়",list:["কৰ্তা-ক্ৰিয়াৰ মিল আৰু সাধাৰণ ভুল চিনাক্তকৰণ।","কাল আৰু সিহঁতৰ সঠিক ব্যৱহাৰ।","পূৰ্বসৰ্গ আৰু articles।","সমাৰ্থক, বিপৰীত আৰু এক-শব্দ প্ৰতিস্থাপন।","বাগধাৰা আৰু সিহঁতৰ অৰ্থ।","খালী ঠাই পূৰণ আৰু ক্ল'জ টেষ্ট।"]},{h:"সাধাৰণ ইংৰাজী প্ৰস্তুতিৰ কৌশল",list:["এক সময়ত এটা ব্যাকৰণৰ নিয়ম পুনৰাবৃত্তি কৰক আৰু তাৰ ওপৰত বিশটা প্ৰশ্ন সমাধান কৰক।","প্ৰতিদিনে এটা চুটি অনুচ্ছেদ পঢ়ক আৰু অপৰিচিত শব্দ আৰু সিহঁতৰ অৰ্থ টুকি লওক।","প্ৰতিদিনে পাঁচটা নতুন শব্দ, পাঁচটা সমাৰ্থক আৰু তিনিটা বাগধাৰা শিকক।","বিকল্প বাছনি কৰাৰ আগতে বাক্যটো সম্পূৰ্ণ পঢ়ি ভুল চিনাক্তকৰণৰ অভ্যাস কৰক।","articles, পূৰ্বসৰ্গ আৰু কৰ্তা-ক্ৰিয়াৰ মিলৰ নিয়ম সৰ্বাধিক বাৰে পুনৰাবৃত্তি কৰক।","আপোনাৰ শুদ্ধতা জুখিবলৈ সপ্তাহে এটা সম্পূৰ্ণ ইংৰাজী ছেট চেষ্টা কৰক।"]},{h:"যিবোৰ সাধাৰণ ভুল এৰাই চলিব লাগে",list:["নিয়ম প্ৰয়োগ নকৰি 'শুদ্ধ যেন শুনা যায়' বুলি বিকল্প বাছনি কৰা।","articles আৰু পূৰ্বসৰ্গ এৰি দিয়া, যিবোৰ প্ৰতি বছৰে সোধা হয়।","ব্যৱহাৰ বা উদাহৰণ বাক্য নোহোৱাকৈ শব্দ শিকা।","প্ৰশ্ন চোৱাৰ আগতে গোটেই বোধগম্যতাৰ অনুচ্ছেদ পঢ়া।"]}],faqs:[{q:"ADRE ত সাধাৰণ ইংৰাজীত নম্বৰ লাভ কৰা সহজ নেকি?",a:"হয়। পাঠ্যক্ৰম সীমিত আৰু নিয়মভিত্তিক, গতিকে নিয়মীয়া পুনৰাবৃত্তিৰ সৈতে বেছিভাগ প্ৰাৰ্থীয়ে এই শিতানত গড়তকৈ ভাল নম্বৰ পাব পাৰে।"},{q:"কোনবোৰ ব্যাকৰণৰ বিষয় আটাইতকৈ গুৰুত্বপূৰ্ণ?",a:"কাল, কৰ্তা-ক্ৰিয়াৰ মিল, articles, পূৰ্বসৰ্গ, কৰ্তৃবাচ্য আৰু কৰ্মবাচ্য, আৰু প্ৰত্যক্ষ তথা পৰোক্ষ উক্তি সৰ্বাধিক বাৰে সোধা হয়।"},{q:"মই শব্দভাণ্ডাৰ দ্ৰুতভাৱে কেনেদৰে উন্নত কৰিম?",a:"প্ৰতিদিনে সৰু সৰু গোটত শব্দ আৰু সিহঁতৰ ব্যৱহাৰ শিকক, আৰু সমাৰ্থক, বিপৰীত, এক-শব্দ প্ৰতিস্থাপন তথা বাগধাৰা নিয়মীয়াকৈ পুনৰাবৃত্তি কৰক।"},{q:"axomexam ত অসমীয়াত ইংৰাজী পঢ়িব পাৰিম নেকি?",a:"ব্যাখ্যাবোৰ দ্বিভাষিক, যাতে দুয়ো ভাষাত নিয়মটো স্পষ্ট হয়, আৰু প্ৰশ্নবোৰে ইংৰাজী পৰীক্ষাৰ আৰ্হি অনুসৰণ কৰে।"},{q:"এই পৰীক্ষাবোৰত বোধগম্যতা সোধা হয় নেকি?",a:"হয়, বহু প্ৰশ্নকাকতত প্ৰত্যক্ষ ব্যাকৰণ আৰু শব্দভাণ্ডাৰৰ প্ৰশ্নৰ লগতে এটা চুটি পঢ়া-বোধগম্যতাৰ অনুচ্ছেদও থাকে।"},{q:"axomexam ত সাধাৰণ ইংৰাজীৰ অনুশীলন বিনামূলীয়া নেকি?",a:"হয়। axomexam.in ৰ প্ৰতিটো অনুশীলন ছেট, ব্যাখ্যা আৰু PDF টোকা সম্পূৰ্ণ বিনামূলীয়া, কোনো লগইন বা চাবস্ক্ৰিপচন নাই।"}]},articles:{title:"অসম প্ৰতিযোগিতামূলক পৰীক্ষাৰ বাবে বিনামূলীয়া অধ্যয়ন প্ৰবন্ধ | axomexam",meta:"ADRE, APSC, অসম আৰক্ষী, SSC আৰু ৰে'লৱে পৰীক্ষাৰ বাবে বিনামূলীয়া উচ্চমানৰ অধ্যয়ন প্ৰবন্ধ পঢ়ক। সাধাৰণ জ্ঞান, গণিত, বিজ্ঞান, যুক্তি, ইংৰাজী আৰু কম্পিউটাৰৰ দীঘলীয়া টোকা।",lead:["axomexam ৰ প্ৰবন্ধবোৰ হৈছে দীঘলীয়া অধ্যয়ন সামগ্ৰী, যিয়ে এটা বিষয় গভীৰভাৱে আৰু সৰল ভাষাত ব্যাখ্যা কৰে। এইবোৰ প্ৰশ্ন কৰাৰ আগতে ধাৰণাগত স্পষ্টতা গঢ়িবলৈ লিখা হয়, যাৰ ফলত নতুন বিষয় আৰম্ভ কৰিবলৈ বা বাৰে বাৰে ভুল হোৱা বিষয় পুনৰাবৃত্তি কৰিবলৈ এইবোৰ উপযুক্ত।","সংগ্ৰহটোৱে সাধাৰণ জ্ঞান, গণিত, সাধাৰণ বিজ্ঞান, যুক্তিৰ ক্ষমতা, সাধাৰণ ইংৰাজী আৰু কম্পিউটাৰ সজাগতা সামৰি লয়, গতিকে দুৰ্বল ক্ষেত্ৰ শক্তিশালী কৰিবলৈ বা চিনাকি বিষয়ৰ দ্ৰুত পুনৰাবৃত্তিৰ বাবে উপযুক্ত প্ৰবন্ধ সদায় থাকে।"],sections:[{h:"প্ৰবন্ধ শিতান কেনেদৰে ব্যৱহাৰ কৰিব",p:["ধাৰণাটো বুজিবলৈ এবাৰ প্ৰবন্ধটো পঢ়ক, তাৰ পিছত সম্পৰ্কিত অনুশীলন ছেটটো চেষ্টা কৰক। প্ৰবন্ধবোৰ জাণী সৰল আৰু উদাহৰণমুখী ৰখা হয়, যাতে পৰীক্ষাত এটা একেধৰণৰ প্ৰশ্ন দেখিলে ধাৰণাটো আপোনাৰ লগত থাকে।"]},{h:"উপলব্ধ প্ৰবন্ধৰ শ্ৰেণীবোৰ",list:["সাধাৰণ জ্ঞান — অসমৰ ইতিহাস, সাহিত্য, ভূগোল, ৰাজনীতি, অৰ্থনীতি আৰু কলা তথা সংস্কৃতি।","গণিত — পাটিগণিত, উন্নত গণিত আৰু তথ্য বিশ্লেষণৰ ধাৰণা ধাপে ধাপে ব্যাখ্যা।","সাধাৰণ বিজ্ঞান — পদাৰ্থ বিজ্ঞান, ৰসায়ন আৰু জীৱ বিজ্ঞানৰ বিষয় দৈনন্দিন ভাষাত।","যুক্তিৰ ক্ষমতা — মৌখিক, অ-মৌখিক আৰু বিশ্লেষণাত্মক যুক্তিৰ কৌশল।","সাধাৰণ ইংৰাজী — ব্যাকৰণৰ নিয়ম, শব্দভাণ্ডাৰ গঢ়া আৰু সাধাৰণ ভুলৰ আৰ্হি।","কম্পিউটাৰ সজাগতা — মূল কথা, ছফ্টৱেৰ, MS Office, নেটৱৰ্কিং আৰু চাইবাৰ সুৰক্ষা।"]},{h:"প্ৰবন্ধই আপোনাৰ প্ৰস্তুতিত কেনেদৰে সহায় কৰে",list:["ই এটা নিয়মৰ পিছৰ 'কিয়'টো ব্যাখ্যা কৰে, যি নতুন প্ৰশ্নত প্ৰয়োগ কৰিবলৈ সহায় কৰে।","পৰীক্ষাৰ আগৰ শেষ সপ্তাহবোৰত এইবোৰ আদৰ্শ পুনৰাবৃত্তিৰ সামগ্ৰী।","ই তত্ত্বক বিগত প্ৰশ্নকাকতৰ সমাধান কৰা উদাহৰণৰ সৈতে সংযোগ কৰে।","ই বোধগম্যতা আৰু সাধাৰণ সজাগতাৰ বাবে প্ৰয়োজনীয় পঢ়াৰ অভ্যাস গঢ়ে।"]},{h:"অধ্যয়ন প্ৰবন্ধৰ পৰা সৰ্বাধিক লাভ কৰাৰ টিপছ",list:["কলম লৈ পঢ়ক আৰু মূল কথাবোৰ তথা সূত্ৰ টুকি লওক।","পঢ়াৰ লগে লগে সম্পৰ্কিত অনুশীলন ছেটটো চেষ্টা কৰক।","আপোনাৰ মনত ৰখাৰ ক্ষমতা পৰীক্ষা কৰিবলৈ এসপ্তাহৰ পিছত প্ৰবন্ধটো আকৌ চাওক।","ইংৰাজী আৰু অসমীয়া দুয়ো ভাষাত পৰিভাষা শক্তিশালী কৰিবলৈ দ্বিভাষিক দৃশ্য ব্যৱহাৰ কৰক।"]}],faqs:[{q:"axomexam ত কেনেধৰণৰ প্ৰবন্ধ প্ৰকাশ কৰা হয়?",a:"অসম প্ৰতিযোগিতামূলক পৰীক্ষাৰ বাবে সাধাৰণ জ্ঞান, গণিত, বিজ্ঞান, যুক্তি, ইংৰাজী আৰু কম্পিউটাৰ সজাগতাৰ দীঘলীয়া, সহজ-পঢ়া অধ্যয়ন সামগ্ৰী।"},{q:"প্ৰবন্ধবোৰ ADRE আৰু APSC ৰ বাবে উপযোগী নেকি?",a:"হয়। প্ৰবন্ধবোৰে ADRE, APSC CCE, অসম আৰক্ষী, SSC আৰু ৰে'লৱে প্ৰশ্নকাকতত অহা ধাৰণা আৰু তথ্য সামৰি লয়।"},{q:"অনুশীলন প্ৰশ্নৰ আগতে নে পিছত প্ৰবন্ধ পঢ়া উচিত?",a:"ধাৰণাটো বুজিবলৈ আগতে প্ৰবন্ধটো পঢ়ক, তাৰ পিছত সম্পৰ্কিত অনুশীলন ছেটটো চেষ্টা কৰি আপোনাৰ ভুল পৰ্যালোচনা কৰক।"},{q:"প্ৰবন্ধবোৰ অসমীয়াত উপলব্ধ নেকি?",a:"সামগ্ৰীখন অসমীয়া আৰু ইংৰাজী দুয়ো পঢ়ুৱৈক সহায় কৰিবলৈ সজোৱা হৈছে, আৰু মূল পৰিভাষাবোৰ দুয়ো ভাষাত ব্যাখ্যা কৰা হয়।"},{q:"নতুন প্ৰবন্ধ কিমান সঘনাই যোগ কৰা হয়?",a:"নতুন প্ৰবন্ধ নিয়মীয়াকৈ যোগ কৰা হয়, গতিকে আপোনাৰ পাঠ্যক্ৰম আগবাঢ়ি যোৱাৰ লগে লগে পৃষ্ঠাটো আকৌ চাওক।"},{q:"প্ৰবন্ধ শিতান বিনামূলীয়াকৈ ব্যৱহাৰ কৰিব পাৰি নেকি?",a:"হয়। axomexam.in ৰ প্ৰতিটো প্ৰবন্ধ আৰু অধ্যয়ন সমল সম্পূৰ্ণ বিনামূলীয়া, কোনো লগইন বা চাবস্ক্ৰিপচন নাই।"}]},math:{title:"ADRE, APSC আৰু অসম আৰক্ষী পৰীক্ষাৰ বাবে গণিত | axomexam",meta:"ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱেৰ বাবে বিনামূলীয়া গণিত অনুশীলন। পাটিগণিত, উন্নত গণিত, পৰিসংখ্যা আৰু তথ্য বিশ্লেষণ — দ্বিভাষিক ধাপে ধাপে সমাধানৰ সৈতে।",lead:["গণিত বা পৰিমাণাত্মক যোগ্যতা ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱে পৰীক্ষাৰ সৰ্বাধিক নম্বৰ দিয়া ক্ষেত্ৰবোৰৰ এটা। বিষয়টোৱে অনুশীলনক পুৰস্কৃত কৰে: যিমান বেছি আৰ্হি আপুনি দেখিছে, সিমান দ্ৰুত আৰু শুদ্ধভাৱে পৰীক্ষাৰ দিনা সমাধান কৰিব।","axomexam ত গণিতক পাটিগণিত, উন্নত গণিত, আৰু পৰিসংখ্যা তথা তথ্য বিশ্লেষণত ভাগ কৰা হৈছে। প্ৰতিটো শিতান ভেটিৰ পৰা পৰীক্ষাৰ স্তৰৰ প্ৰশ্নলৈ গঢ়ি উঠে, যাতে আপুনি এক সময়ত এটা ক্ষেত্ৰ শক্তিশালী কৰিব পাৰে।"],sections:[{h:"অসম পৰীক্ষাত গণিত কিয় গুৰুত্বপূৰ্ণ",p:["সংখ্যাগত ক্ষমতাই বহু প্ৰশ্ন বহন কৰে আৰু সাধাৰণতে এই শিতানটোৱেই সেই ঠাই য'ত ভালদৰে প্ৰস্তুত প্ৰাৰ্থীয়ে আগবাঢ়ি যায়। ধাৰণাবোৰ নিৰ্দিষ্ট আৰু আৰ্হিবোৰ পুনৰাবৃত্তি হয়, গতিকে গণিতে বেছিভাগ অন্য বিষয়তকৈ প্ৰস্তুতিৰ সময়ত ভাল প্ৰতিদান দিয়ে।"]},{h:"axomexam ত সামৰি লোৱা গণিতৰ শিতানবোৰ",list:["পাটিগণিত — সংখ্যা পদ্ধতি, শতাংশ, অনুপাত, লাভ-ক্ষতি, গড়, সময় আৰু কাম, সময় আৰু দূৰত্ব, আৰু সৰল তথা চক্ৰবৃদ্ধি সুত।","উন্নত গণিত — বীজগণিত, জ্যামিতি, ত্ৰিকোণমিতি, সংখ্যা পদ্ধতি আৰু উচ্চ স্তৰৰ সমস্যা সমাধান।","পৰিসংখ্যা আৰু তথ্য বিশ্লেষণ — গড়, টেবুল, বাৰ চাৰ্ট, পাই চাৰ্ট আৰু ৰেখা লেখ।"]},{h:"গণিত প্ৰস্তুতিৰ কৌশল",list:["এটা অধ্যায়ৰ উন্নত প্ৰশ্নলৈ যোৱাৰ আগতে ভেটিটো আয়ত্ত কৰক।","প্ৰতিটো প্ৰশ্ন দীঘল পদ্ধতিত সমাধান নকৰি চুটি কৌশল শিকি প্ৰয়োগ কৰক।","পৰীক্ষাই দাবী কৰা গতি গঢ়িবলৈ টাইমাৰ লৈ অনুশীলন কৰক।","এখন সূত্ৰৰ টোকাবহী ৰাখক আৰু নিয়মীয়াকৈ পুনৰাবৃত্তি কৰক।","প্ৰতিটো ভুল উত্তৰ বিশ্লেষণ কৰি ভুলটো ধাৰণাগত নে অসাৱধানতাৰ পৰা হ'ল বিচাৰক।","সপ্তাহে এটা সম্পূৰ্ণ গণিতৰ মক টেষ্ট লৈ আপোনাৰ শুদ্ধতা জুখক।"]},{h:"যিবোৰ সাধাৰণ ভুল এৰাই চলিব লাগে",list:["স্পষ্ট ভেটি নোহোৱাকৈ উন্নত প্ৰশ্ন চেষ্টা কৰা।","তথ্য বিশ্লেষণ এৰি দিয়া, যি সাৱধান পঢ়ুৱৈৰ বাবে সহজ নম্বৰ দিয়ে।","আসন্ন মানৰ অভ্যাস নকৰাৰ বাবে সময়ৰ চাপত গণনাৰ ভুল কৰা।","প্ৰশ্নৰ প্ৰকাৰৰ পৰ্যাপ্ত বৈচিত্ৰ্য অনুশীলন নকৰা।"]}],faqs:[{q:"ADRE ৰ বাবে কোনবোৰ গণিতৰ বিষয় আটাইতকৈ গুৰুত্বপূৰ্ণ?",a:"পাটিগণিতেই মূল, বিশেষকৈ শতাংশ, অনুপাত, গড়, লাভ-ক্ষতি, সময় আৰু কাম আৰু সময়-বেগ-দূৰত্ব। উন্নত গণিত আৰু তথ্য বিশ্লেষণে বাকী নম্বৰবোৰ যোগ কৰে।"},{q:"অসম আৰক্ষী আৰু ADRE ৰ বাবে উন্নত গণিত প্ৰয়োজন নেকি?",a:"মৌলিক বীজগণিত আৰু জ্যামিতি উপযোগী, কিন্তু গুৰুত্ব পাটিগণিতৰ ওপৰতেই থাকে। APSC আৰু কাৰিকৰী পদৰ বাবে উন্নত গণিতত বেছি দখল প্ৰয়োজন।"},{q:"মই মোৰ গণনাৰ গতি কেনেদৰে বঢ়াব পাৰোঁ?",a:"নামতা, বৰ্গ, ঘনক আৰু শতাংশৰ পৰা ভগ্নাংশলৈ মান মনত ৰাখক, আৰু সময়বদ্ধ ছেটৰ সৈতে আসন্ন মানৰ কৌশল অনুশীলন কৰক।"},{q:"প্ৰতিদিনে গণিতত কিমান সময় দিয়া উচিত?",a:"নিয়মীয়া ভুল পৰ্যালোচনা আৰু সাপ্তাহিক মক টেষ্টৰ সৈতে দিনে এঘণ্টাৰ পৰা দেৰ ঘণ্টা একাগ্ৰ অনুশীলন যথেষ্ট।"},{q:"মই অসমীয়াত গণিত অনুশীলন কৰিব পাৰিম নেকি?",a:"হয়। সকলো অনুশীলন ছেট আৰু ধাপে ধাপে ব্যাখ্যা দ্বিভাষিক আৰু অসমীয়া বা ইংৰাজীত পঢ়িব পাৰি।"},{q:"axomexam ত গণিতৰ অনুশীলন বিনামূলীয়া নেকি?",a:"হয়। axomexam.in ৰ প্ৰতিটো অনুশীলন ছেট, ব্যাখ্যা আৰু PDF টোকা সম্পূৰ্ণ বিনামূলীয়া, কোনো লগইন বা চাবস্ক্ৰিপচন নাই।"}]},reasoning:{title:"ADRE, APSC আৰু অসম আৰক্ষীৰ বাবে যুক্তিৰ ক্ষমতাৰ প্ৰশ্ন | axomexam",meta:"ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱেৰ বাবে বিনামূলীয়া যুক্তি অনুশীলন। মৌখিক, অ-মৌখিক আৰু বিশ্লেষণাত্মক যুক্তি — দ্বিভাষিক ধাপে ধাপে ব্যাখ্যা আৰু সময়বদ্ধ ছেটৰ সৈতে।",lead:["যুক্তিৰ ক্ষমতাই মনত ৰখা তথ্যৰ পৰিৱৰ্তে যুক্তিসংগত আৰু বিশ্লেষণাত্মক চিন্তা পৰীক্ষা কৰে। ই মৌখিক যুক্তি, অ-মৌখিক যুক্তি আৰু বিশ্লেষণাত্মক তথা সমালোচনাত্মক যুক্তিত বিভক্ত, আৰু একেলগে এইবোৰে ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱে পৰীক্ষাত এটা নম্বৰ দিয়া শিতান গঠন কৰে।","যুক্তিত গতি আৰু শুদ্ধতাই নম্বৰ নিৰ্ধাৰণ কৰে, গতিকে সময়বদ্ধ অনুশীলন অপৰিহাৰ্য। axomexam ত তিনিওটা শাখাৰ অধ্যায়ভিত্তিক ছেটৰ পিছত বিশদ ব্যাখ্যা আছে, যাতে আপুনি যুক্তি আৰু গতি দুয়োটা প্ৰশিক্ষণ দিব পাৰে।"],sections:[{h:"কিয় যুক্তি উচ্চ-নম্বৰ শিতান",p:["যুক্তিৰ প্ৰশ্নবোৰে নিৰ্দিষ্ট আৰ্হি অনুসৰণ কৰে, যিবোৰ প্ৰশ্নকাকতবোৰত পুনৰাবৃত্তি হয়। এবাৰ প্ৰাৰ্থীয়ে শ্ৰেণী, সংকেত, বিন্যাস আৰু বিবৃতিভিত্তিক প্ৰশ্নৰ মানক নিয়ম শিকিলে শিতানটো দ্ৰুত আৰু নিৰ্ভৰযোগ্য হৈ পৰে। ইয়াত নিয়মীয়া অনুশীলনৰ বাহিৰে অন্য অধ্যয়ন সামগ্ৰীৰ প্ৰয়োজন নাই।"]},{h:"axomexam ত সামৰি লোৱা যুক্তিৰ শাখাবোৰ",list:["মৌখিক যুক্তি — সাদৃশ্য, শ্ৰেণীবিভাগ, শ্ৰেণী, সংকেত-অৱগুঞ্জন, ৰক্তসম্পৰ্ক, দিশ অনুভৱ, স্থান নিৰ্ণয়, ন্যায়বাক্য আৰু ঘড়ী-পঞ্জিকা।","অ-মৌখিক যুক্তি — চিত্ৰ শ্ৰেণী, দাপোন আৰু পানীৰ প্ৰতিবিম্ব, কাগজ ভাঁজ আৰু কটা, অন্তৰ্নিহিত চিত্ৰ, চিত্ৰ মেট্ৰিক্স, চিত্ৰ গণনা আৰু ঘনক তথা পাশা।","বিশ্লেষণাত্মক আৰু সমালোচনাত্মক যুক্তি — আসন বিন্যাস, ধাঁধা, অসমতা, আৰু ধাৰণা, সিদ্ধান্ত, তৰ্ক আৰু কাৰ্যপন্থাৰ দৰে বিবৃতিভিত্তিক অধ্যায়।"]},{h:"যুক্তি প্ৰস্তুতিৰ কৌশল",list:["এটা অধ্যায়ৰ নিয়ম শিকক, তাৰ পিছত তাৰ ওপৰত অন্ততঃ বিশটা প্ৰশ্নৰ ছেট সমাধান কৰক।","বিন্যাস, ৰক্তসম্পৰ্ক আৰু দিশৰ বাবে মনত সমাধান নকৰি চিত্ৰ আঁকক।","যুক্তি দ্ৰুতভাৱে সলনি কৰিবলৈ অভ্যস্ত হ'বলৈ মিশ্ৰ ছেট অনুশীলন কৰক।","শুদ্ধতাৰ লগে লগে গতি বাঢ়িবলৈ প্ৰতিটো ছেট সময় জুখক।","ভুল উত্তৰবোৰ তৎক্ষণাত পৰ্যালোচনা কৰি হেৰুওৱা নিয়মটো টুকি লওক।","সপ্তাহে এটা সম্পূৰ্ণ যুক্তিৰ মক টেষ্ট চেষ্টা কৰক।"]},{h:"যিবোৰ সাধাৰণ ভুল এৰাই চলিব লাগে",list:["প্ৰশ্নৰ প্ৰতিটো অংশৰ সৈতে পৰীক্ষা নকৰি যুক্তিটো অনুমান কৰা।","সহজ প্ৰশ্ন ৰৈ থকাৰ সময়ত এটা ধাঁধাত আটকি থকা।","অচিনাকি যেন লাগে বুলি অ-মৌখিক যুক্তি এৰি দিয়া।","পৰ্যাপ্ত বৈচিত্ৰ্য অনুশীলন নকৰা, যাৰ ফলত পৰীক্ষাত অচিনাকি আৰ্হিবোৰ কঠিন যেন লাগে।"]}],faqs:[{q:"ADRE আৰু অসম আৰক্ষীত কিমান যুক্তিৰ প্ৰশ্ন আহে?",a:"পদ আৰু প্ৰশ্নকাকতৰ ওপৰত নিৰ্ভৰ কৰি যুক্তিৰ শিতানত সাধাৰণতে 15ৰ পৰা 25 টা প্ৰশ্ন থাকে।"},{q:"কোনটো যুক্তিৰ শাখা আটাইতকৈ গুৰুত্বপূৰ্ণ?",a:"তিনিওটা সোধা হয়, কিন্তু মৌখিক আৰু বিশ্লেষণাত্মক যুক্তিত সাধাৰণতে অ-মৌখিক যুক্তিতকৈ বেছি প্ৰশ্ন থাকে।"},{q:"মই যুক্তিৰ গতি কেনেদৰে বঢ়াব পাৰোঁ?",a:"মানক নিয়মবোৰ শিকি তাৰ পিছত সময়বদ্ধ ছেট অনুশীলন কৰক। বিন্যাস আৰু ধাঁধাৰ বাবে চিত্ৰ আঁকিলেও বহু সময় ৰাহি হয়।"},{q:"নতুনকৈ আৰম্ভ কৰা প্ৰাৰ্থীৰ বাবে যুক্তি কঠিন নেকি?",a:"নহয়। ই আটাইতকৈ অনুশীলন-বান্ধৱ শিতানবোৰৰ এটা। ধাৰাবাহিক দৈনিক অনুশীলনৰ সৈতে নতুনকৈ আৰম্ভ কৰা প্ৰাৰ্থীয়ে দ্ৰুতভাৱে উন্নতি কৰে।"},{q:"মই অসমীয়াত যুক্তি প্ৰস্তুতি কৰিব পাৰিম নেকি?",a:"হয়। প্ৰশ্ন আৰু ব্যাখ্যা দ্বিভাষিক আৰু পঢ়ি থাকোঁতে আপুনি অসমীয়া আৰু ইংৰাজীৰ মাজত সলনি কৰিব পাৰে।"},{q:"axomexam ত যুক্তিৰ অনুশীলন বিনামূলীয়া নেকি?",a:"হয়। axomexam.in ৰ প্ৰতিটো অনুশীলন ছেট, ব্যাখ্যা আৰু PDF টোকা সম্পূৰ্ণ বিনামূলীয়া, কোনো লগইন বা চাবস্ক্ৰিপচন নাই।"}]},computer:{title:"ADRE, অসম আৰক্ষী আৰু APSC ৰ বাবে কম্পিউটাৰ সজাগতা প্ৰশ্ন | axomexam",meta:"ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে'লৱেৰ বাবে বিনামূলীয়া কম্পিউটাৰ সজাগতা অনুশীলন। মূল কথা, হাৰ্ডৱেৰ, ছফ্টৱেৰ, MS Office, নেটৱৰ্কিং, চাইবাৰ সুৰক্ষা, DBMS আৰু সংখ্যা পদ্ধতি।",lead:["কম্পিউটাৰ সজাগতা ADRE, অসম আৰক্ষী, APSC, DHS, DME, গুৱাহাটী উচ্চ ন্যায়ালয় আৰু অন্য ৰাজ্যিক নিযুক্তি পৰীক্ষাত প্ৰস্তুতি তথা নম্বৰ লাভ কৰিবলৈ আটাইতকৈ দ্ৰুত শিতানবোৰৰ এটা। বেছিভাগ প্ৰশ্ন প্ৰত্যক্ষ আৰু তথ্যভিত্তিক, গতিকে চুটি, একাগ্ৰ পুনৰাবৃত্তিৰ সৈতে প্ৰায় সম্পূৰ্ণ নম্বৰ নিশ্চিত কৰিব পাৰি।","axomexam ত বিষয়টো মূল কথা আৰু হাৰ্ডৱেৰ, ছফ্টৱেৰ আৰু অপাৰেটিং ছিষ্টেম, MS Office, নেটৱৰ্কিং আৰু ইণ্টাৰনেট, চাইবাৰ সুৰক্ষা, আৰু DBMS তথা সংখ্যা পদ্ধতি আৰু চুটি কৌশলত বিভক্ত। প্ৰতিটো অধ্যায় স্পষ্ট ব্যাখ্যাৰ সৈতে অনুশীলন ছেটলৈ সংযুক্ত।"],sections:[{h:"কম্পিউটাৰ সজাগতাই কি সামৰি লয়",p:["পাঠ্যক্ৰম আৰম্ভ হয় কম্পিউটাৰৰ মূল কথা, সিহঁতৰ প্ৰজন্ম, ইনপুট আৰু আউটপুট যন্ত্ৰ আৰু স্মৃতিৰ পৰা, তাৰ পিছত ছফ্টৱেৰ, অপাৰেটিং ছিষ্টেম আৰু এপ্লিকেচন পেকেজলৈ যায়। নেটৱৰ্কিং আৰু ইণ্টাৰনেট, চাইবাৰ সুৰক্ষা আৰু ডেটাবেছৰ ধাৰণাই শিতানটো সম্পূৰ্ণ কৰে।"]},{h:"axomexam ত সামৰি লোৱা কম্পিউটাৰৰ অধ্যায়বোৰ",list:["কম্পিউটাৰৰ মূল কথা আৰু হাৰ্ডৱেৰ — প্ৰজন্ম, ইনপুট আৰু আউটপুট যন্ত্ৰ, স্মৃতি, সংৰক্ষণ আৰু CPU।","ছফ্টৱেৰ আৰু অপাৰেটিং ছিষ্টেম — ছফ্টৱেৰৰ প্ৰকাৰ, অপাৰেটিং ছিষ্টেমৰ কাম, ফাইল পৰিচালনা আৰু সাধাৰণ Windows তথা Linux বৈশিষ্ট্য।","MS Office ছুইট — Word, Excel আৰু PowerPoint, মেনু বিকল্প, চুটি কৌশল আৰু সূত্ৰসহ।","নেটৱৰ্কিং আৰু ইণ্টাৰনেট — নেটৱৰ্কৰ প্ৰকাৰ আৰু ট'প'লজি, IP ঠিকনা, প্ৰ'ট'কল, ব্ৰাউজাৰ, ইমেইল আৰু ইণ্টাৰনেট সেৱা।","চাইবাৰ সুৰক্ষা — ভাইৰাছ, মেলৱেৰ, ফিছিং, হেকিং, পাছৱৰ্ড, এনক্ৰিপচন আৰু সুৰক্ষিত ইণ্টাৰনেট অভ্যাস।","DBMS, সংখ্যা পদ্ধতি আৰু চুটি কৌশল — ডেটাবেছৰ মূল কথা, সংখ্যা পদ্ধতিৰ ৰূপান্তৰ আৰু কীবৰ্ড চুটি কৌশল।"]},{h:"অসম পৰীক্ষাত সৰ্বাধিক পুনৰাবৃত্তি হোৱা কম্পিউটাৰৰ বিষয়",list:["কম্পিউটাৰৰ প্ৰজন্ম আৰু সিহঁতৰ বৈশিষ্ট্য।","ইনপুট, আউটপুট আৰু সংৰক্ষণ যন্ত্ৰ উদাহৰণসহ।","সাধাৰণ কাৰ্যৰ বাবে কীবৰ্ড চুটি কৌশল।","মৌলিক MS Word আৰু MS Excel ফলন আৰু সূত্ৰ।","সাধাৰণ কম্পিউটাৰ সংক্ষিপ্ত ৰূপৰ সম্পূৰ্ণ ৰূপ।","কম্পিউটাৰ ভাইৰাছৰ প্ৰকাৰ আৰু চাইবাৰ সুৰক্ষাৰ টিপছ।"]},{h:"কম্পিউটাৰ সজাগতা প্ৰস্তুতিৰ কৌশল",list:["সংক্ষিপ্ত ৰূপ আৰু সম্পূৰ্ণ ৰূপৰ এপৃষ্ঠাৰ তালিকা বনাই প্ৰতিদিনে পুনৰাবৃত্তি কৰক।","কীবৰ্ড চুটি কৌশল কম্পিউটাৰত প্ৰকৃততে ব্যৱহাৰ কৰি শিকক।","ইনপুট, আউটপুট আৰু সংৰক্ষণ যন্ত্ৰৰ এটা সৰু টেবুল প্ৰস্তুত কৰক।","মৌলিক Excel সূত্ৰ আৰু Word মেনু বিকল্প অনুশীলন কৰক।","সংখ্যা পদ্ধতিৰ ৰূপান্তৰ কেইটামান উদাহৰণৰ সৈতে পুনৰাবৃত্তি কৰক।","প্ৰতিটো বিষয় পঢ়াৰ পিছত অধ্যায়ভিত্তিক ছেট এটা চেষ্টা কৰক।"]},{h:"যিবোৰ সাধাৰণ ভুল এৰাই চলিব লাগে",list:["সহজ যেন লাগে বুলি বিষয়টো এৰি দিয়া, আৰু পিছত সম্পূৰ্ণ ৰূপবোৰ পাহৰি যোৱা।","RAM আৰু ROM, বা হাৰ্ডৱেৰ আৰু ছফ্টৱেৰৰ দৰে একেধৰণৰ শব্দ মিহলাই পেলোৱা।","চুটি কৌশল অনুশীলন নকৰা, যিবোৰ প্ৰতি বছৰে প্ৰত্যক্ষভাৱে সোধা হয়।","ভেটি অস্পষ্ট ৰাখি উন্নত বিষয় পঢ়া।"]}],faqs:[{q:"ADRE আৰু অসম আৰক্ষীত কম্পিউটাৰ সজাগতা সোধা হয় নেকি?",a:"হয়। ই সাধাৰণ সজাগতা শিতানৰ অংশ আৰু নম্বৰ লাভ কৰিবলৈ আটাইতকৈ সহজ ক্ষেত্ৰবোৰৰ এটা, কাৰণ বেছিভাগ প্ৰশ্ন প্ৰত্যক্ষ আৰু তথ্যভিত্তিক।"},{q:"কম্পিউটাৰ সজাগতা প্ৰস্তুতি কৰিবলৈ কিমান সময় লাগে?",a:"পাঠ্যক্ৰম সৰু আৰু বেছিভাগ তথ্যভিত্তিক হোৱাৰ বাবে এৰ পৰা দুই সপ্তাহৰ একাগ্ৰ পুনৰাবৃত্তি সাধাৰণতে যথেষ্ট।"},{q:"কোনবোৰ কম্পিউটাৰৰ বিষয় আটাইতকৈ গুৰুত্বপূৰ্ণ?",a:"মূল কথা, হাৰ্ডৱেৰ আৰু ছফ্টৱেৰৰ পাৰ্থক্য, MS Office চুটি কৌশল আৰু সূত্ৰ, নেটৱৰ্কিংৰ মূল কথা আৰু চাইবাৰ সুৰক্ষা সৰ্বাধিক বাৰে সোধা হয়।"},{q:"এই শিতান প্ৰস্তুতি কৰিবলৈ কম্পিউটাৰ প্ৰয়োজন নেকি?",a:"চুটি কৌশল আৰু MS Office ৰ বাবে কম্পিউটাৰে সহায় কৰে, কিন্তু তত্ত্বখন টোকা আৰু অনুশীলন প্ৰশ্নৰ পৰা যিকোনো যন্ত্ৰত প্ৰস্তুতি কৰিব পাৰি।"},{q:"মই অসমীয়াত কম্পিউটাৰ সজাগতা পঢ়িব পাৰিম নেকি?",a:"হয়। axomexam ৰ অনুশীলন ছেট আৰু ব্যাখ্যা দ্বিভাষিক আৰু অসমীয়া বা ইংৰাজীত পঢ়িব পাৰি।"},{q:"axomexam ত কম্পিউটাৰ সজাগতাৰ অনুশীলন বিনামূলীয়া নেকি?",a:"হয়। axomexam.in ৰ প্ৰতিটো অনুশীলন ছেট, ব্যাখ্যা আৰু PDF টোকা সম্পূৰ্ণ বিনামূলীয়া, কোনো লগইন বা চাবস্ক্ৰিপচন নাই।"}]}};function Xs(e){return u.lang==="as"&&ga[e]?ga[e]:Ks[e]||""}const va={quant:["অনুশীলন আৰম্ভ কৰাৰ আগতে এই শিতানৰ মূল সূত্ৰ আৰু ধাৰণাসমূহ পুনৰালোচনা কৰক।","ঘড়ী লগাই প্ৰশ্ন সমাধান কৰক, যাতে পৰীক্ষাৰ দিনা প্ৰয়োজনীয় গতিত অভ্যস্ত হয়।","প্ৰতিটো ভুল উত্তৰৰ ব্যাখ্যা পঢ়ক আৰু কিয় ভুল কৰিছিল সেইটো টুকি লওক।","কেইদিনমানৰ পিছত একেখিনি ছেটলৈ ঘূৰি আহি নিজৰ শুদ্ধতা বাঢ়িছে নে নাই পৰীক্ষা কৰক।"],general:["প্ৰথমে বিষয়ৰ টোকা এবাৰ পঢ়ক, তাৰ পিছত সম্পৰ্কিত প্ৰশ্ন সমাধান কৰি নিজৰ স্মৃতি পৰীক্ষা কৰক।","যি তথ্যবোৰ বাৰে বাৰে পাহৰি যাই সেইবোৰ চিহ্নিত কৰি চুটি চুটি অধিবেশনত পুনৰালোচনা কৰক।","দুয়োটা ভাষাত অনুশীলন কৰক, যাতে একেখিনি তথ্য অসমীয়া আৰু ইংৰাজী দুয়োতে চিনি পায়।","শুদ্ধ উত্তৰ দিয়া প্ৰশ্নৰো ব্যাখ্যা পঢ়ক, যাতে মনত ৰখাৰ শক্তি বাঢ়ে।"]};function Zs(e){const a=["math","arithmetic","advanced-math","statistics-and-data-interpretation","science","physics","chemistry","biology","reasoning","verbal-reasoning","analytical-critical-reasoning","non-verbal-reasoning","computer","dbms-number-shortcuts"].indexOf(e)!==-1;return u.lang==="as"?a?va.quant:va.general:a?["Revise the basic formulas and concepts of this section before you begin practising.","Attempt the questions under a timer so that you get used to the speed expected on exam day.","Read the explanation for every wrong answer and note down exactly why you missed it.","Return to the same sets after a few days and check whether your accuracy has improved."]:["Read the topic notes once, then attempt the related questions to test your recall.","Mark the facts you keep forgetting and revise them in short, repeated sessions.","Practise in both languages so you can recognise the same fact in Assamese and English.","Review the explanations even for questions you answered correctly to strengthen retention."]}function en(e){const t=e.info||"",a=e.items||[],s=e.tips||[],n=e.faqs||[],o=u.lang==="as",i=a.length?`<h3 style="color:var(--ink,#0f172a); margin-top:22px;">${c(o?"ইয়াত কি কি সামৰি লোৱা হৈছে":"What is covered here")}</h3><ul style="margin:8px 0 0 20px; line-height:1.9;">${a.map(p=>`<li><strong>${c(p.name)}</strong>${p.count?` &mdash; ${p.count} ${c(p.unit||"topics")}`:""}</li>`).join("")}</ul>`:"",l=s.length?`<h3 style="color:var(--ink,#0f172a); margin-top:22px;">${c((o?"কেনেকৈ প্ৰস্তুতি ল'ব: ":"How to prepare ")+(e.name||""))}</h3><ul style="margin:8px 0 0 20px; line-height:1.9;">${s.map(p=>`<li>${c(p)}</li>`).join("")}</ul>`:"",r=n.length?`<h3 style="color:var(--ink,#0f172a); margin-top:24px;">${c(o?"সঘনাই সোধা প্ৰশ্ন":"Frequently Asked Questions")}</h3><div class="seo-faq">${n.map(p=>`<details style="border-bottom:1px solid var(--border,#e2e8f0); padding:12px 0;"><summary style="cursor:pointer; font-weight:700; color:var(--ink,#0f172a);">${c(p.q)}</summary><p style="margin:8px 0 0;">${c(p.a)}</p></details>`).join("")}</div>`:"";return`
      <section class="section seo-deep" style="padding-bottom:48px;">
        <div class="info-panel" style="background:var(--bg,#ffffff); border:1px solid var(--border,#e2e8f0); border-radius:18px; padding:28px 24px; line-height:1.8; color:var(--ink-soft,#475569); max-width:900px; margin:0 auto; text-align:left;">
          <h2 style="margin-top:0; color:var(--ink,#0f172a);">${c(e.h2||e.name||"")}</h2>
          ${t?`<p>${c(t)}</p>`:""}
          ${i}
          ${l}
          ${r}
        </div>
      </section>`}function Xe(e,t){if(!e||!t)return;const a=document.createElement("div");a.innerHTML=en(t),a.firstElementChild&&e.appendChild(a.firstElementChild)}function tn(e){return!e||!e.length?"":'<h3 style="color:var(--ink,#0f172a); margin-top:22px;">'+(u.lang==="as"?"সঘনাই সোধা প্ৰশ্ন":"Frequently Asked Questions")+'</h3><div class="seo-faq">'+e.map(a=>'<details style="border-bottom:1px solid var(--border,#e2e8f0); padding:12px 0;"><summary style="cursor:pointer; font-weight:700; color:var(--ink,#0f172a);">'+c(a.q)+'</summary><p style="margin:8px 0 0;">'+c(a.a)+"</p></details>").join("")+"</div>"}function an(e){return(e||[]).map(t=>{let a='<h3 style="color:var(--ink,#0f172a); margin-top:22px;">'+c(t.h)+"</h3>";return t.p&&t.p.length&&(a+=t.p.map(s=>"<p>"+c(s)+"</p>").join("")),t.list&&t.list.length&&(a+='<ul style="margin:8px 0 0 20px; line-height:1.9;">'+t.list.map(s=>"<li>"+c(s)+"</li>").join("")+"</ul>"),a}).join("")}function sn(e){const t=(e.lead||[]).map(s=>"<p>"+c(s)+"</p>").join(""),a=e.h2||String(e.title||"").replace(/\s*\|\s*axomexam\s*$/i,"");return'<section class="section seo-deep" data-axo-deep="1" style="padding-bottom:48px;"><div class="info-panel" style="background:var(--bg,#ffffff); border:1px solid var(--border,#e2e8f0); border-radius:18px; padding:28px 24px; line-height:1.8; color:var(--ink-soft,#475569); max-width:900px; margin:0 auto; text-align:left;"><h2 style="margin-top:0; color:var(--ink,#0f172a);">'+c(a)+"</h2>"+t+an(e.sections)+tn(e.faqs)+"</div></section>"}function V(e,t){const a=t&&t.id?u.lang==="as"&&Js[t.id]||ba[t.id]:null;if(a){const r=document.createElement("div");r.innerHTML=sn(a),r.firstElementChild&&e.appendChild(r.firstElementChild);return}const s=t.name||"",n=t.info||Xs(t.id)||"",o=(t.faqs||[]).slice(),i=t.count||0,l=t.total||0;if(!t.noDefaults){const r=u.lang==="as";o.push({q:r?s+" axomexam ত বিনামূলীয়া নেকি?":"Is "+s+" available for free on axomexam?",a:r?"হয়। axomexam.in ৰ প্ৰতিটো মক টেষ্ট, প্ৰশ্ন-সংগ্ৰহ, ব্যাখ্যা আৰু PDF টোকা সম্পূৰ্ণ বিনামূলীয়া। কোনো লগইন, চাবস্ক্ৰিপচন বা গুপুত মাচুল নাই।":"Yes. Every mock test, question bank, explanation and PDF note on axomexam.in is completely free. There is no login, subscription or hidden charge."}),o.push({q:r?s+" অসমীয়া আৰু ইংৰাজী দুয়ো ভাষাত পঢ়িব পাৰিম নেকি?":"Can I study "+s+" in Assamese as well as English?",a:r?"হয়। প্ৰশ্ন আৰু ব্যাখ্যা দ্বিভাষিক। পঢ়ি থাকোঁতে অসমীয়া আৰু ইংৰাজীৰ মাজত সলনি কৰিব পাৰে, যাৰ ফলত একেখিনি ধাৰণা দুয়ো ভাষাত দৃঢ় হয়।":"Yes. Questions and explanations are bilingual. You can switch between Assamese and English while reading so the same concept is reinforced in both languages."}),i>0&&o.push({q:r?s+" ৰ বাবে কিমান সমল উপলব্ধ?":"How much material is available for "+s+"?",a:r?"এই শিতানত এতিয়া "+i+" টা বিষয়"+(l>0?" আৰু প্ৰায় "+l+" টা প্ৰশ্ন":"")+" আছে, নতুন প্ৰশ্ন যোগ হোৱাৰ লগে লগে নিয়মীয়াকৈ হালনাগাদ কৰা হয়।":"This section currently offers "+i+" topics"+(l>0?" with around "+l+" questions":"")+" and is updated regularly as new questions are added."})}Xe(e,{h2:t.h2||s+(u.lang==="as"?" — পৰিচয়":" - Overview"),name:s,info:n,items:t.items||[],tips:t.tips||Zs(t.id),faqs:o})}function nn(e){if(!/(?:sqrt|√|\^)\(|[\^_]\{/i.test(e))return e;const t=[],a=new Map;for(let n=0;n<e.length;n++){const o=e[n];if(o==="("||o==="{")t.push(n);else if((o===")"||o==="}")&&t.length){const i=t.pop();e[i]===(o===")"?"(":"{")&&a.set(i,n)}}const s=new Map;return e.replace(/sqrt\(|√\(|\^[({]|_\{|[)}]/gi,(n,o)=>{if(n===")"||n==="}")return s.get(o)||n;const i=o+n.length-1,l=a.get(i);if(l==null||l===i+1)return n;if(n[0]==="^"||n[0]==="_"){const r=n[0]==="^"?"sup":"sub";return s.set(l,"</"+r+">"),"<"+r+">"}return s.set(l,"</span>"),'&radic;<span style="text-decoration:overline;padding-left:1px;">'})}function L(e){if(e==null)return"";let t=String(e);return/\$[^$]+\$|\\\([^\\]+\\\)/.test(t)||(t=c(t),t=nn(t),t=t.replace(/\^([\-\+]?(?:[0-9০-৯]+|[a-zA-Z\u0980-\u09FF]+))/g,"<sup>$1</sup>"),t=t.replace(/_([0-9০-৯]+|[a-zA-Z\u0980-\u09FF]+)/g,(s,n,o,i)=>i[o-1]==="_"?s:"<sub>"+n+"</sub>"),t=t.replace(/\+\/-/g,"&plusmn;"),t=t.replace(/&lt;=/g,"&le;").replace(/&gt;=/g,"&ge;")),t}function fe(e){return!e||!/\$|\\\(|\\\[/.test(e.textContent||"")?Promise.resolve():Ws().then(function(){if(typeof renderMathInElement=="function")try{renderMathInElement(e,{delimiters:[{left:"$$",right:"$$",display:!0},{left:"$",right:"$",display:!1},{left:"\\(",right:"\\)",display:!1},{left:"\\[",right:"\\]",display:!0}],throwOnError:!1})}catch{}}).catch(function(){})}function B(e,t,a){if(!e)return"";const s=a||(u.mock&&u.mock.testLang?u.mock.testLang:u.lang),n=s==="en"?"english":"assamese",o=f=>f==null?"":Array.isArray(f)?f.map(v=>`<div class="qa-step-line" style="margin:0 0 6px 0; padding:0; line-height:1.65; text-align:left;">${L(v)}</div>`).join(""):typeof f=="object"?o(f[s]||f.as||f.en||Object.values(f)[0]||""):String(f),i=f=>t==="answer"?It(e,f,s):f;if(t==="answer"){const f=ya(e),v=K(e,s),g=e.answer!==void 0?e.answer:e.a,y=Array.isArray(g)||g&&typeof g=="object"&&Object.keys(g).some(w=>Array.isArray(g[w]));if(f>=0&&f<v.length&&v[f]!==void 0&&String(v[f]).trim()!==""&&!y)return o(It(e,f,s))}if(e[n]&&typeof e[n]=="object"){if(e[n][t]!==void 0)return o(i(e[n][t]));const f=t==="question"?"q":t==="answer"?"a":t==="explanation"?"exp":"";if(f&&e[n][f]!==void 0)return o(i(e[n][f]))}const l=`${t}_${s}`;if(e[l]!==void 0&&e[l]!==null)return o(i(e[l]));const r=t==="question"?"q":t==="answer"?"a":t==="explanation"?"exp":"";if(r){const f=`${r}_${s}`;if(e[f]!==void 0&&e[f]!==null)return o(i(e[f]))}const p=[t];t==="question"&&p.push("q","question_text","headline","title"),t==="answer"&&p.push("a","ans","content","body","description"),t==="explanation"&&p.push("exp","desc","key_points","summary");for(const f of p){const v=e[f];if(v!=null)return o(i(v))}if(t==="answer"){const f=Number.isInteger(e.answer)?e.answer:Number.isInteger(e.correct)?e.correct:Number.isInteger(e.correct_index)?e.correct_index:-1;if(f>=0&&K(e,s)[f]!==void 0)return o(It(e,f,s))}const h=`${t}_as`,m=`${t}_en`;return e[h]!==void 0&&e[h]!==null?o(e[h]):e[m]!==void 0&&e[m]!==null?o(e[m]):""}function ge(e,t){if(e==null)return"";if(typeof e=="string")return e;if(Array.isArray(e))return e.join(`
`);const a=t||(u.mock&&u.mock.testLang?u.mock.testLang:u.lang),s=e[a]||e.as||e.en||"";return Array.isArray(s)?s.join(`
`):String(s)}function K(e,t){const a=t||u.mock&&u.mock.testLang||u.lang,s=xa(e,a);if(a!=="as"||s.length<2||s.some(o=>!o.trim())||new Set(s).size===s.length)return s;const n=xa(e,"en");return n.length!==s.length||n.some(o=>!o.trim())||new Set(n).size!==n.length?s:s.map((o,i)=>s.indexOf(o)===s.lastIndexOf(o)?o:n[i]+" ("+o+")")}function xa(e,t){if(!e)return[];const a=t||(u.mock&&u.mock.testLang?u.mock.testLang:u.lang),s=a==="en"?"english":"assamese";if(e[s]&&Array.isArray(e[s].options))return e[s].options.map(String);if(e.options&&typeof e.options=="object"&&!Array.isArray(e.options)){const o=e.options[a]||e.options.as||e.options.en;if(Array.isArray(o))return o.map(String)}if(Array.isArray(e.options)&&e.options.length)return e.options.map(o=>typeof o=="string"?o:typeof o=="object"&&o!==null?o[a]||o.as||o.en||"":String(o));const n=e[`options_${a}`];return Array.isArray(n)&&n.length?n.map(String):Array.isArray(e.options_as)&&e.options_as.length?e.options_as.map(String):Array.isArray(e.options_en)&&e.options_en.length?e.options_en.map(String):[]}function It(e,t,a){const s=K(e,a);if(!s||!s.length)return t;const n="ABCDEFGHIJ";let o=-1;if(Number.isInteger(t))o=t;else if(typeof t=="string"){const r=/^[\(\[]?\s*([a-jA-J])\s*[\)\]]?[.)]?$/.exec(t.trim());r&&(o=n.indexOf(r[1].toUpperCase()))}if(o<0||o>=s.length)return t;const i=n[o]||"",l=s[o];return l==null||String(l).trim()===""?i||t:i?`(${i}) ${l}`:String(l)}function ya(e){if(!e)return-1;const t=[e.correct,e.correct_index,e.answer,e.a];for(const a of t){if(Number.isInteger(a))return a;if(typeof a=="string"){const s=/^[\(\[]?\s*([a-jA-J])\s*[\)\]]?[.)]?$/.exec(a.trim());if(s)return"ABCDEFGHIJ".indexOf(s[1].toUpperCase())}}return-1}function Rt(e){return e==null?"":String(e).replace(/<\s*script[\s\S]*?<\s*\/\s*script\s*>/gi,"").replace(/<\s*script[\s\S]*$/gi,"").replace(/\son[a-z]+\s*=\s*"[^"]*"/gi,"").replace(/\son[a-z]+\s*=\s*'[^']*'/gi,"").replace(/\son[a-z]+\s*=\s*[^\s>]+/gi,"").replace(/javascript\s*:/gi,"")}function on(e){if(!e)return"";const t=e&&typeof e=="object"&&!Array.isArray(e)?e:{rows:e},a=Array.isArray(t.head)?t.head:Array.isArray(t.headers)?t.headers:[],s=Array.isArray(t.rows)?t.rows:[];if(!a.length&&!s.length)return"";const n=i=>i==null?"":L(ge(i));return`
      <div class="nv-table-wrap">${t.caption?`<div class="nv-table-cap">${c(ge(t.caption))}</div>`:""}
        <table class="nv-table">
          ${a.length?`<thead><tr>${a.map(i=>`<th>${n(i)}</th>`).join("")}</tr></thead>`:""}
          <tbody>${s.map(i=>`<tr>${(Array.isArray(i)?i:[]).map(l=>`<td>${n(l)}</td>`).join("")}</tr>`).join("")}</tbody>
        </table>
      </div>`}function Te(e){if(!e)return"";const t=[];return e.fig&&t.push(`<div class="nv-media">${Rt(e.fig)}</div>`),e.table&&t.push(on(e.table)),t.join("")}function Le(e){return!e||!Array.isArray(e.options)||!e.options.some(t=>t&&typeof t=="object"&&t.fig)?null:e.options.map((t,a)=>{const n=t&&typeof t=="object"&&t.option?String(t.option):"ABCDEFGHIJ"[a]||"";return!t||typeof t!="object"?{letter:n,fig:"",text:String(t||"")}:{letter:n,fig:Rt(t.fig||""),text:ge(t)||""}})}function $e(e,{compact:t}={}){const a=Le(e);return a?`
      <div class="nv-fig-grid${t?" nv-fig-grid-compact":""}">
        ${a.map(s=>`
          <div class="nv-fig-item">
            <div class="nv-fig-key">(${s.letter})</div>
            <div class="nv-fig-box">${s.fig||(s.text?`<span class="nv-fig-textonly">${L(s.text)}</span>`:"")}</div>
            ${s.fig&&s.text?`<div class="nv-fig-cap">${L(s.text)}</div>`:""}
          </div>`).join("")}
      </div>`:""}function Ze(e){return e==null?"":typeof e=="object"?ge(e):String(e)}function et(e){return e&&typeof e=="object"&&typeof e.fig=="string"?Rt(e.fig):""}function rn(){const e=b("footer.site-footer")||b("footer");if(!e)return;const t=u.uiLang==="as";e.innerHTML=`
      <div style="max-width:1100px; margin:0 auto; padding:32px 16px 20px; box-sizing:border-box; color:#ffffff;">
        <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:flex-start; gap:24px; padding-bottom:24px; border-bottom:1px solid rgba(255,255,255,0.15);">
          <div style="flex:1; min-width:240px; text-align:left;">
            <div style="margin-bottom:10px; color:#ffffff;">
              <svg width="152" height="30" viewBox="0 0 152 30" fill="none" xmlns="http://www.w3.org/2000/svg" style="display:inline-block; vertical-align:middle;">
                <defs>
                  <linearGradient id="gradLogoFooter" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#6366f1" />
                    <stop offset="100%" stop-color="#3b82f6" />
                  </linearGradient>
                </defs>
                <rect width="30" height="30" rx="8" fill="url(#gradLogoFooter)"/>
                <text x="15" y="21" fill="#ffffff" font-family="'Plus Jakarta Sans', Arial, sans-serif" font-weight="900" font-size="16" text-anchor="middle">A</text>
                <text x="38" y="21" fill="#ffffff" font-family="'Plus Jakarta Sans', Arial, sans-serif" font-weight="900" font-size="16" letter-spacing="-0.4">axomexam<tspan fill="#38bdf8">.in</tspan></text>
              </svg>
            </div>
            <p style="font-size:0.86rem; color:#f8fafc; line-height:1.55; margin:0; max-width:320px; font-weight:400;">
              ${t?"অসমৰ সৰ্ববৃহৎ দ্বিভাষিক প্ৰতিযোগিতামূলক পৰীক্ষাৰ প্ৰস্তুতি মঞ্চ। ADRE, অসম আৰক্ষী, APSC আদি পৰীক্ষাৰ বিনামূলীয়া সমল।":"Assam's premier bilingual competitive exam preparation portal. Free study notes, mock tests and previous papers."}
            </p>
            <p class="footer-contact">
              ${t?"যোগাযোগ:":"Contact:"} <a href="mailto:contact@axomexam.in">contact@axomexam.in</a>
            </p>
          </div>
          
          <div style="display:flex; gap:40px; flex-wrap:wrap;">
            <div style="text-align:left;">
              <span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.8px; color:#ffffff; display:block; margin-bottom:12px;">${t?"দ্ৰুত লিংক":"Quick Links"}</span>
              <ul style="list-style:none; padding:0; margin:0; display:flex; flex-direction:column; gap:8px; font-size:0.86rem;">
                <li><a href="/" style="color:#ffffff; text-decoration:none; font-weight:500; transition:opacity 0.2s;">${t?"গৃহপৃষ্ঠা":"Home"}</a></li>
                <li><a href="/previous-year" style="color:#ffffff; text-decoration:none; font-weight:500; transition:opacity 0.2s;">${t?"বিগত বৰ্ষৰ প্ৰশ্ন":"Previous Papers"}</a></li>
                <li><a href="/editorial-policy/" class="axo-editorial-link">${t?"সম্পাদকীয় নীতি":"Editorial Policy"}</a></li>
                <li><a href="/editorial-team/" class="axo-editorial-link">${t?"সম্পাদকীয় দল":"Editorial Team"}</a></li>
                <li><a href="/sources/" class="axo-editorial-link">${t?"চৰকাৰী উৎস":"Official Sources"}</a></li>
                <li><a href="/updates/" class="axo-editorial-link">${t?"সমল হালনাগাদ":"Content Updates"}</a></li>
                <li><a href="${t?"/as/download-app/":"/download-app/"}" style="color:#ffffff; text-decoration:none; font-weight:500; transition:opacity 0.2s;">${t?"এপ ডাউনলোড":"Download App"}</a></li>
                <li><a href="/submit" style="color:#ffffff; text-decoration:none; font-weight:500; transition:opacity 0.2s;">${t?"প্ৰশ্ন প্ৰেৰণ কৰক":"Submit Q&A"}</a></li>
              </ul>
            </div>

            <div style="text-align:left;">
              <span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.8px; color:#ffffff; display:block; margin-bottom:12px;">${t?"আইনী নীতি":"Legal & Info"}</span>
              <ul style="list-style:none; padding:0; margin:0; display:flex; flex-direction:column; gap:8px; font-size:0.86rem;">
                <li><a href="/about" style="color:#ffffff; text-decoration:none; font-weight:500; transition:opacity 0.2s;">${t?"আমাৰ বিষয়ে":"About Us"}</a></li>
                <li><a href="/contact" style="color:#ffffff; text-decoration:none; font-weight:500; transition:opacity 0.2s;">${t?"যোগাযোগ কৰক":"Contact Us"}</a></li>
                <li><a href="/privacy" style="color:#ffffff; text-decoration:none; font-weight:500; transition:opacity 0.2s;">${t?"গোপনীয়তা নীতি":"Privacy Policy"}</a></li>
                <li><a href="/terms" style="color:#ffffff; text-decoration:none; font-weight:500; transition:opacity 0.2s;">${t?"নীতি আৰু চৰ্তসমূহ":"Terms & Conditions"}</a></li>
                <li><a href="/disclaimer" style="color:#ffffff; text-decoration:none; font-weight:500; transition:opacity 0.2s;">${t?"দাবীত্যাগ":"Disclaimer"}</a></li>
              </ul>
            </div>
          </div>
        </div>

        <div class="footer-bottom-bar">
          <span class="fbb-made">Made for Assam Competitive Aspirants</span>
          <span class="fbb-contact">${t?"যোগাযোগ কৰক :":"Contact us :"} <a href="mailto:contact@axomexam.in">contact@axomexam.in</a></span>
          <span class="fbb-copy">© ${new Date().getFullYear()} <strong>axomexam.in</strong>. All Rights Reserved.</span>
        </div>
      </div>
    `}function tt(){const e=b("#master-search");e&&(e.placeholder=D("search.placeholder","en")),M("[aria-label]").forEach(t=>{const a=t.getAttribute("data-aria-i18n");a&&t.setAttribute("aria-label",d(a))}),rn(),cn(),le()}let re=null,Ie=null,wa=!1;function ka(){const e=typeof CONFIG<"u"&&CONFIG.WHATSAPP||{},t=String(e.PHONE||"").replace(/[^\d]/g,"");if(!t)return"";const a=d("wa.prefill")||e.MESSAGE||"";return"https://wa.me/"+t+(a?"?text="+encodeURIComponent(a):"")}function ln(){if(re)return re;const e=ka();if(!e)return null;const t=document.createElement("a");return t.id="wa-chat",t.className="wa-chat",t.href=e,t.target="_blank",t.rel="noopener noreferrer",t.setAttribute("aria-label",d("wa.chatHint")),t.innerHTML=`<span class="wa-chat-ico" aria-hidden="true">${Ps()}</span><span class="wa-chat-text" data-wa-text>${c(d("wa.chat"))}</span>`,document.body.appendChild(t),re=t,t}function cn(){if(!re)return;const e=ka();e&&(re.href=e),re.setAttribute("aria-label",d("wa.chatHint"));const t=re.querySelector("[data-wa-text]");t&&(t.textContent=d("wa.chat"))}function $a(){re&&re.classList.toggle("is-hidden",wa)}function at(e){wa=!!e,$a()}function dn(){const e=ln();if(!e)return;const t=b("footer.site-footer")||b("footer");if(Ie&&(Ie.disconnect(),Ie=null),!("IntersectionObserver"in window)||!t){e.classList.add("is-visible");return}Ie=new IntersectionObserver(a=>{a.forEach(s=>e.classList.toggle("is-visible",s.isIntersecting))},{threshold:0,rootMargin:"0px 0px -10% 0px"}),Ie.observe(t),$a()}function pn(){const e=document.querySelector(".header-center .theme-toggle")||document.querySelector(".site-header .theme-toggle"),t=q();if(e&&!document.querySelector(".desktop-lang-toggle")){const a=document.createElement("div");a.className="desktop-lang-toggle",a.setAttribute("data-lang-switch","1"),a.innerHTML=`
        <button type="button" class="glang-btn ${t?"":"active"}" data-glang="en">EN</button>
        <button type="button" class="glang-btn ${t?"active":""}" data-glang="as">অসমীয়া</button>
      `,e.insertAdjacentElement("beforebegin",a)}M(".glang-btn").forEach(a=>{a.addEventListener("click",s=>{s.preventDefault();const n=a.dataset.glang;if(n==="as"!==q()){if(document.querySelector(`link[rel="alternate"][hreflang="${n}"]`)){window.location.href=it(ot()+window.location.search+window.location.hash);return}if(u.uiLang!==n){u.uiLang=n,document.body.setAttribute("data-ui-lang",n);try{localStorage.setItem("axomexam-ui-lang",n)}catch{}M(".glang-btn").forEach(o=>{o.classList.toggle("active",o.dataset.glang===u.uiLang)}),tt(),st(),nt(),pt()}}})})}function un(e){const t=[],a={},s=[],n=(i,l,r,p)=>{const h=[l.id,r?r.id:"",p?p.id:""].filter(Boolean).concat([i.id]).join("/"),m={path:h,cat:l,sub:r,section:p,topic:i,title:i.title||i.name,desc:i.description,tags:i.tags||[],nQuestions:(i.questions||[]).length,pdf:i.pdf||null,popularity:Number(i.popularity)||0};a[h]=m,s.push(m)},o=i=>{i.name=i.name||{en:i.id,as:i.id},i.description=i.description||{};const l=i.subcategories||[];if(l.length)l.forEach(r=>{r.name=r.name||{en:r.id,as:r.id};const p=r.sections||[];if(p.length)p.forEach(h=>{h.name=h.name||{en:h.id,as:h.id},(h.topics||[]).forEach(m=>n(m,i,r,h))});else if((r.topics||[]).length)(r.topics||[]).forEach(h=>n(h,i,r,null));else{const h={id:r.id,name:r.name,description:r.description,popularity:Number(r.popularity)||0},m=[i.id,r.id].join("/"),f={path:m,cat:i,sub:r,section:null,topic:h,title:h.name,desc:h.description,tags:[],nQuestions:0,pdf:null,popularity:h.popularity};a[m]=f,s.push(f)}});else{const r=i.sections||[];r.length?r.forEach(p=>{p.name=p.name||{en:p.id,as:p.id},(p.topics||[]).forEach(h=>n(h,i,null,p))}):(i.topics||[]).forEach(p=>n(p,i,null,null))}t.push(i)};return(e.categories||[]).forEach(o),{categories:t,topicMap:a,topicIndex:s}}function mn(e){if(!e||typeof e!="object")return;u.counts=e;const t=e.topicCounts||{};u.topicIndex.forEach(a=>{Object.prototype.hasOwnProperty.call(t,a.path)&&(a.nQuestions=Number(t[a.path])||0)}),typeof e.examsTotal=="number"&&(u.examQuestionTotal=e.examsTotal,u.examTotalLoaded=!0),typeof e.mockTotal=="number"&&(u.mockTotal=e.mockTotal),typeof e.questionsTotal=="number"&&(u.questionsTotal=e.questionsTotal),typeof e.pdfsTotal=="number"&&(u.pdfsTotal=e.pdfsTotal),typeof e.topicsTotal=="number"&&(u.topicsTotal=e.topicsTotal)}function O(e){const t=u.categories.find(a=>a.id===e);return t&&t.color||(typeof CATEGORY_COLORS<"u"?CATEGORY_COLORS[e]||CATEGORY_COLORS.default:"#0ea5e9")}function hn(e){const t=u.categories.find(a=>a.id===e);return t&&t.icon||(typeof CATEGORY_ICONS<"u"?CATEGORY_ICONS[e]:"A")||"A"}function be(e){const t=typeof CATEGORY_ICON_SVG<"u"&&CATEGORY_ICON_SVG[e];return t?`<span class="cat-svg">${t}</span>`:c(hn(e))}function Ae(e,t){const a=String(e||"");if(typeof TOPIC_ICON_RULES<"u"){for(const[s,n]of TOPIC_ICON_RULES)if(s.test(a))return`<span class="cat-svg">${n}</span>`}return be(t)}function Re(e){return u.topicIndex.filter(t=>t.cat.id===e.id).length}function Aa(){const e=u.categories.slice(),t=e.findIndex(a=>a.id==="articles");if(t!==-1){const[a]=e.splice(t,1),s=e.findIndex(n=>n.id==="computer");s!==-1?e.splice(s+1,0,a):e.push(a)}return e}function fn(e,t){const a=e.subcategories||e.sections||[],s=!!(a&&a.length),n=t&&t.split("/")[0]===e.id;return`
      <li class="${s?"has-drop":""}">
        <a class="nav-link ${n?"active":""}" href="/category/${e.id}">
          <span>${c(ee(e.name))}</span>
          ${s?'<span class="caret"></span>':""}
        </a>
        ${s?gn(e,t):""}
      </li>`}function gn(e,t){return`
      <div class="dropdown">
        ${(e.subcategories||e.sections||[]).map(s=>{const n=s.sections;return n&&n.length?`
              <div class="has-drop">
                <a href="/category/${e.id}/${s.id}">
                  <span>${c(ee(s.name))}</span><span class="d-caret"></span>
                </a>
                <div class="dropdown">
                  ${n.map(l=>`
                    <a href="/category/${e.id}/${s.id}/${l.id}">
                      <span>${c(ee(l.name))}</span>
                    </a>`).join("")}
                </div>
              </div>`:`<a href="${!(s.topics&&s.topics.length)?`/topic/${e.id}/${s.id}`:`/category/${e.id}/${s.id}`}">${c(ee(s.name))}</a>`}).join("")}
      </div>`}const bn=["gk","science","math","history","reasoning"],vn=["gk","math","science","reasoning"],xn=["english","computer"];function st(){const e=b("#nav-list");if(!e)return;e.setAttribute("lang","en");const t=u.uiLang;u.uiLang="en";try{const a=Sa(),s=l=>u.categories.find(r=>r.id===l),n=l=>{const r=s(l);return r?fn(r,a):""},o=[te("/",d("nav.home"),a),...vn.map(n),te("/mock-test",d("nav.mock"),a),te("/exams",d("nav.exams"),a),te("/downloads",d("nav.downloads"),a),te("/leaderboard",d("nav.leaderboard"),a)],i=[...xn.map(n),te("/current-affairs",d("nav.currentAffairsShort"),a),te("/exam-wise-mock-test",d("nav.examMock"),a),te("/short-notes",d("nav.shortNotes"),a),te("/previous-year",d("nav.previousYear"),a),te("/contact",d("nav.contact"),a),yn(a)];e.innerHTML=o.join("")+'<li class="nav-break" aria-hidden="true"></li>'+i.join("")}finally{u.uiLang=t}}function I(){return q()?"/as/exams":"/exams"}function Ca(e){return e==="/exams"?I():E(e)}function te(e,t,a){return`<li><a class="nav-link ${a.split("/")[0]===e.replace(/^\//,"")?"active":""}" href="${Ca(e)}">${c(t)}</a></li>`}function yn(e){const t=e.split("/")[0],a=["ebooks","submit","articles","download-app"].includes(t),s=u.categories.find(i=>i.id==="articles"),n=s?`
          <div class="has-drop">
            <a class="${t==="articles"?"active":""}" href="/category/articles">
              <span>${c(ee(s.name))}</span><span class="d-caret"></span>
            </a>
            <div class="dropdown">
              ${(s.subcategories||s.sections||[]).map(i=>`
                <a href="/category/articles/${i.id}"><span>${c(ee(i.name))}</span></a>`).join("")}
            </div>
          </div>`:"",o=[["/submit",d("nav.submit")],["/ebooks",d("nav.ebooks")],["/download-app",d("nav.downloadApp")]].map(([i,l])=>`<a class="${t===i.replace(/^\//,"")?"active":""}" href="${i}">${c(l)}</a>`).join("");return`
      <li class="has-drop">
        <a class="nav-link ${a?"active":""}" href="/categories">
          <span>${c(d("nav.more"))}</span><span class="caret"></span>
        </a>
        <div class="dropdown">
          ${n}
          ${o}
        </div>
      </li>`}function nt(){const e=b("#mobile-nav");if(!e)return;const t=Sa(),s=Aa().filter(g=>g.id!=="articles"),n=s.findIndex(g=>g.id==="computer");s.splice(n===-1?s.length:n,0,{id:"current-affairs",isCurrentAffairs:!0});const o=Ce(),i=g=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${g}</svg>`,l=(g,y)=>`<span class="m-ico" style="--mc:${y}">${/^\s*<(?:svg|span)\b/i.test(g)?g:i(g)}</span>`,r=g=>{const y=g.replace(/^\//,"").replace(/\/$/,"");return y==="mock-test"?o[0]==="mock-test":y==="exam-wise-mock-test"?o[0]==="exam-wise-mock-test":t===y||t.split("/")[0]===y},p=s.map(g=>{if(g.isCurrentAffairs)return`
        <li class="m-cat">
          <div class="m-row">
            <a class="m-item ${t.split("/")[0]==="current-affairs"?"active":""}" href="/current-affairs">
              ${l(vt.globe,"#ef4444")}
              <span class="m-txt"><b>${c(d("nav.currentAffairs"))}</b></span>
            </a>
          </div>
        </li>`;const y=g.subcategories||g.sections||[];return`
        <li class="m-cat">
          <div class="m-row">
            <a class="m-item ${t.split("/")[0]===g.id?"active":""}" href="/category/${g.id}">
              ${l(be(g.id),O(g.id))}
              <span class="m-txt">
                <b>${c(ee(g.name))}</b>
                <small>${Re(g)} ${c(d("cat.topics"))}</small>
              </span>
            </a>
            ${y.length?`<button class="m-toggle" data-toggle data-target="${g.id}" aria-label="toggle"><span class="caret"></span></button>`:""}
          </div>
          ${y.length?`<div class="m-sub" id="msub-${g.id}">${y.map(w=>{const $=w.sections;return $&&$.length?`
                <div class="m-row m-sub-row">
                  <a class="m-sub-link" href="/category/${g.id}/${w.id}">${c(ee(w.name))}</a>
                  <button class="m-toggle m-toggle-sm" data-toggle data-target="${g.id}-${w.id}" aria-label="toggle"><span class="caret"></span></button>
                </div>
                <div class="m-sub m-nested" id="msub-${g.id}-${w.id}">
                  ${$.map(S=>`<a class="m-sub-link" href="/category/${g.id}/${w.id}/${S.id}">${c(ee(S.name))}</a>`).join("")}
                </div>`:`<a class="m-sub-link" href="${!(w.topics&&w.topics.length)?`/topic/${g.id}/${w.id}`:`/category/${g.id}/${w.id}`}">${c(ee(w.name))}</a>`}).join("")}</div>`:""}
        </li>`}),m=[{href:"/mock-test",key:"nav.mock",color:"#0ea5e9",svg:'<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5"/><path d="M9 2h6"/>'},{href:"/exam-wise-mock-test",key:"nav.examMock",color:"#6366f1",svg:'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',isNew:!0},{href:"/short-notes",key:"nav.shortNotes",color:"#0d9488",svg:'<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/><path d="M8 7h8M8 11h5"/>'},{href:"/ebooks",key:"nav.ebooks",color:"#f59e0b",svg:'<path d="M2 4h6a4 4 0 0 1 4 4v12a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v12a3 3 0 0 1 3-3h7z"/>'},{href:"/exams",key:"nav.exams",color:"#8b5cf6",svg:'<path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>'},{href:"/downloads",key:"nav.downloads",color:"#0d9488",svg:'<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>'},{href:"/leaderboard",key:"nav.leaderboard",color:"#f59e0b",svg:'<path d="M8 21h8"/><path d="M12 17v4"/><path d="M17 4h3v3a4 4 0 0 1-4 4"/><path d="M7 4H4v3a4 4 0 0 0 4 4"/><path d="M7 3h10v5a5 5 0 0 1-10 0z"/>'}].map(g=>`
      <a class="m-tile ${r(g.href)?"active":""}" href="${Ca(g.href)}" style="--mc:${g.color}">
        ${g.isNew?`<span class="m-new">${u.uiLang==="as"?"নতুন":"NEW"}</span>`:""}
        ${l(g.svg,g.color)}
        <b>${c(d(g.key))}</b>
      </a>`),v=[{href:"/previous-year",key:"nav.previousYear",color:"#10b981",svg:'<path d="M9 12h6"/><path d="M9 16h4"/><path d="M7 3v3"/><path d="M17 3v3"/><rect x="4" y="5" width="16" height="16" rx="2"/><path d="M8 9h8a1 1 0 0 1 1 1v7a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1v-7a1 1 0 0 1 1-1z"/>'},{href:"/submit",key:"nav.submit",color:"#e11d48",svg:'<path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/>'},{href:"/download-app",key:"nav.downloadApp",color:"#16a34a",svg:'<rect x="7" y="2" width="10" height="20" rx="2.2"/><path d="M12 7v7"/><path d="m9.5 11.5 2.5 2.5 2.5-2.5"/>'},{href:"/contact",label:u.uiLang==="as"?"যোগাযোগ":"Contact Us",color:"#64748b",svg:'<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>'}].map(g=>`
      <a class="m-more ${r(g.href)?"active":""}" href="${g.href}" style="--mc:${g.color}">
        ${l(g.svg,g.color)}
        <span>${c(g.label||d(g.key))}</span>
      </a>`);e.innerHTML=`
      <li class="m-block">
        <p class="m-label">${c(d("nav.quickStart"))}</p>
        <div class="m-tiles">${m.join("")}</div>
      </li>
      <li class="m-block">
        <p class="m-label">${c(d("nav.categories"))}</p>
        <ul class="m-cats">${p.join("")}</ul>
      </li>
      <li class="m-block">
        <p class="m-label">${c(d("mmenu.extra"))}</p>
        <div class="m-more-grid">${v.join("")}</div>
      </li>`,M("[data-toggle]",e).forEach(g=>{g.addEventListener("click",y=>{y.preventDefault(),y.stopPropagation();const w=b(`#msub-${g.dataset.target}`);w&&(w.classList.toggle("open"),g.classList.toggle("open"))})})}function Ce(){let e=window.location.pathname.replace(/^\/|\/$/g,"");return e=e.replace(/^as(?:\/|$)/,""),window.location.search&&window.location.search.startsWith("?/")&&(e=window.location.search.slice(2).replace(/~and~/g,"&"),window.history.replaceState(null,null,"/"+e)),e.split("/").filter(Boolean)}function q(){return/^\/as(\/|$)/.test(window.location.pathname)}function E(e){return q()&&/^\/(?:exam-wise-)?mock-test(?:[/?#]|$)/.test(e)?"/as"+e:e}function ot(){const e=window.location.pathname,t=e.match(/^\/as(\/.*)?$/);return t?t[1]||"/":"/as"+e}function Sa(){return Ce().filter(e=>e!=="category"&&e!=="topic"&&e!=="mock-test").join("/")}const wn=["_gl","_ga","_gac"];function it(e){try{const t=new URL(e,window.location.origin);let a=!1;return wn.forEach(s=>{t.searchParams.has(s)&&(t.searchParams.delete(s),a=!0)}),a?t.pathname+t.search+t.hash:e}catch{return e}}function Ea(){const e=it(window.location.href);e!==window.location.href&&window.history.replaceState(null,null,e)}function rt(e){return/^\/(?:as\/)?previous-year\/railway\/2023(?:\/index\.html|\/)?$/.test(e)}function lt(e){if(e=it(e),rt(location.pathname)||rt(new URL(e,location.href).pathname)){window.location.assign(e);return}if(Va(location.pathname)!==Va(new URL(e,location.href).pathname)){window.location.assign(e);return}window.history.pushState(null,null,e),st(),nt(),pt()}function Dt(){const e=document.documentElement,t=e.style.scrollBehavior;e.style.scrollBehavior="auto",window.scrollTo(0,0),e.style.scrollBehavior=t}function ct(e,t){if(!e)return!1;let a=null;try{a=document.getElementById(e)||document.querySelector(`[name="${CSS.escape(e)}"]`)}catch{a=document.getElementById(e)}if(!a)return!1;const s=parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--header-h"))||0,n=a.getBoundingClientRect().top+window.pageYOffset-s-16,o=document.documentElement,i=o.style.scrollBehavior;return o.style.scrollBehavior=t?"smooth":"auto",window.scrollTo(0,Math.max(0,n)),t?setTimeout(()=>{o.style.scrollBehavior=i},600):o.style.scrollBehavior=i,!0}function kn(){const e=window.location.hash;if(!e||e==="#")return;let t=e.slice(1);try{t=decodeURIComponent(t)}catch{}if(ct(t,!1))try{history.replaceState(history.state,"",window.location.pathname+window.location.search)}catch{}}function Ma(e){const t=e.head.querySelector('link[rel="canonical"]');return t?new URL(t.href).pathname:""}function $n(){try{const e=Ce();if(e[0]==="short-notes"||e[0]==="download-app"||rt(location.pathname)||e[0]==="previous-year"&&Ma(document)===dt(location.pathname))return;let t="axomexam | Assam Exam Preparation – Mock Tests, Previous Papers & PDF Notes",a="Free bilingual (Assamese & English) Q&A, mock tests and PDF notes for Assam exam, ADRE, APSC and Assam Police preparation.";if(e[0]==="topic"){const i=u.topicMap[e.slice(1).join("/")];if(i){const l=x(i.topic.title||i.title);t=l?l+" | axomexam":t;const r=x(i.topic.description||i.desc);r&&(a=r)}}else if(e[0]==="category"&&e[1]){const i=u.categories.find(l=>l.id===e[1]);if(i){const l=x(i.name);t=l?l+" | axomexam":t;const r=x(i.description);r&&(a=r)}}else if(e[0]==="mock-test"){const i=u.categories.find(r=>r.id===e[1]),l=i?x(i.name):"";t=(l?l+" ":"")+"Mock Test | axomexam"}else if(e[0]==="exam-wise-mock-test"){const i=(u.exams||[]).find(h=>h.id===e[1]),l=i?x(i.title):"",r=i&&e[2]?(i.sections||[]).find(h=>h.id===e[2]):null,p=r?x(r.title):"";p?(t=p+" Mock Test — "+l+" | axomexam",a="Take a free timed "+p+" mock test for "+l+" with instant scoring and bilingual answer review."):l?(t=l+" Mock Test | axomexam",a="Take free timed mock tests for "+l+" subject-wise with instant scoring and bilingual answer review."):(t="Exam-wise Mock Test | axomexam",a="Take free exam-wise timed mock tests for Assam Police, ADRE Grade III and ADRE Grade IV — instant scoring and bilingual answer review.")}else if(e[0]==="previous-year")t="Previous Year Question Papers | axomexam";else if(e[0]==="trending")t="Trending Topics | axomexam";else if(e[0]==="downloads")t="Download Free PDF Notes | axomexam";else if(e[0]==="ebooks")t=e[1]?"Read E-Book Online | axomexam":"E-Books Library | axomexam",a="Free online e-books for Assam competitive exams (ADRE, APSC, Assam Police) — Assam History, Indian History, Art & Culture, Polity, Economy and Geography. Read online in English and Assamese, no PDF download.";else if(e[0]==="exams"){const i=(u.exams||[]).find(f=>f.id===e[1]),l=i?_(i):"",r=i&&e[2]?(i.sections||[]).find(f=>f.id===e[2]):null,p=r?x(r.title):"",h=r&&e[3]?(r.subcategories||[]).find(f=>f.id===e[3]):null,m=h?x(h.title):"";m?(t=m+(p?" — "+p:"")+" | axomexam",a="Practise "+m+" MCQs with answers and explanations for Assam Police Constable (AB & UB) and other competitive exams in Assam."):p?t=p+(l?" — "+l:"")+" | axomexam":e[1]?t=(l?l+" ":"")+"Exam Book | axomexam":t="Your Exams | axomexam",m||(a="Choose your exam and prepare subject-wise — syllabus, Elementary Mathematics, General English, Logical Reasoning & Mental Ability, Assam's History, Geography & Culture and General Knowledge & Current Affairs. Read online in English and Assamese.")}else if(e[0]==="current-affairs"){const i=(e[1]||"").replace(/-/g," ").replace(/\b\w/g,l=>l.toUpperCase());i?(t=i+" Current Affairs Q&A | axomexam",a="Free "+i+" current affairs questions with explained answers in Assamese and English — updated regularly by the axomexam team."):(t="Free Current Affairs Questions & Answers | axomexam",a="Free bilingual current affairs Q&A for Assam competitive exams — sports, awards, appointments, economy, environment and more, updated by the axomexam team.")}else e[0]==="categories"?t="All Categories | axomexam":["about","privacy","privacy-policy","terms","disclaimer","contact","submit","editorial-policy","editorial-team","sources","updates"].includes(e[0])&&(t=({about:"About Us",privacy:"Privacy Policy","privacy-policy":"Privacy Policy",terms:"Terms & Conditions",disclaimer:"Disclaimer",contact:"Contact Us",submit:"Submit Q&A","editorial-policy":"Editorial Policy","editorial-team":"Editorial Team",sources:"Official Sources",updates:"Content Updates"}[e[0]]||"axomexam")+" | axomexam");document.title=t;let s=document.querySelector('meta[name="description"]');s||(s=document.createElement("meta"),s.name="description",document.head.appendChild(s)),s.content=a;let n=window.location.pathname;n.endsWith("/")||(n+="/");const o=document.querySelector('link[rel="canonical"]');o&&(o.href=window.location.origin+n)}catch{}}const qa=Object.create(null);let Pa=null;function An(){const e=document.querySelector("section.ca-rich");return e?e.getAttribute("data-ca-rich"):null}function Ta(){const e=document.querySelector("section.ca-rich");e&&e.remove();const t=Array.from(document.head.childNodes),a=t.findIndex(s=>s.nodeType===8&&/ca-rich-schema:/.test(s.nodeValue||""));if(a!==-1)for(let s=a;s<t.length;s++){const n=t[s],o=n.nodeType===8&&/\/ca-rich-schema/.test(n.nodeValue||"");if(n.parentNode&&n.parentNode.removeChild(n),o)break}}async function Cn(e){const t=Pa={},a=An();if(!e){a!==null&&Ta();return}if(a===e)return;const s=e==="index"?"/current-affairs/":"/current-affairs/"+encodeURIComponent(e)+"/";let n=qa[s];if(n===void 0)try{const y=await fetch(s,{cache:"no-store"});if(!y.ok)return;n=qa[s]=await y.text()}catch{return}if(Pa!==t)return;let o;try{o=new DOMParser().parseFromString(n,"text/html")}catch{return}const i=o.querySelector("section.ca-rich");if(!i)return;const l=Array.from(o.head.childNodes),r=l.findIndex(y=>y.nodeType===8&&/ca-rich-schema:/.test(y.nodeValue||"")),p=[];if(r!==-1)for(let y=r;y<l.length;y++){const w=l[y],$=w.nodeType===8&&/\/ca-rich-schema/.test(w.nodeValue||"");if(p.push(document.importNode(w,!0)),$)break}Ta();const h=document.getElementById("app"),m=document.importNode(i,!0);h&&h.parentNode?h.parentNode.insertBefore(m,h.nextSibling):document.body.appendChild(m),p.forEach(y=>document.head.appendChild(y));const f=o.querySelector("title");f&&f.textContent&&(document.title=f.textContent);const v=o.querySelector('meta[name="description"]'),g=document.querySelector('meta[name="description"]');v&&g&&g.setAttribute("content",v.getAttribute("content")||"")}const La=Object.create(null);let Ia=null;function dt(e){return e?e.length>1&&e.charAt(e.length-1)!=="/"?e+"/":e:"/"}async function Sn(e){const t=Ia={},a=document.querySelector("section.axo-extra-content"),s=document.querySelector("[data-axo-editorial-credit]"),n=a?dt(a.getAttribute("data-axo-path")):null,o=()=>{a&&a.remove(),s&&s.remove()};if(!e){o();return}const i=dt(e);if(n===i)return;let l=La[i];if(l===void 0)try{const y=await fetch(i,{cache:"no-store"});l=La[i]=y.ok?await y.text():""}catch{return}if(Ia!==t)return;if(!l){o();return}let r;try{r=new DOMParser().parseFromString(l,"text/html")}catch{return}const p=/^\/(as\/)?previous-year\//,h=document.head.querySelector('meta[property="og:url"]')?.content,m=h&&p.test(new URL(h,location.origin).pathname);if((p.test(i)||m)&&Ma(r)===i){document.title=r.title;const y='meta[name="description"],meta[name="keywords"],meta[property^="og:"],meta[name^="twitter:"],link[rel="canonical"],link[hreflang],script[type="application/ld+json"]';document.head.querySelectorAll(y).forEach(w=>w.remove()),r.head.querySelectorAll(y).forEach(w=>document.head.appendChild(document.importNode(w,!0)))}const f=r.querySelector("section.axo-extra-content"),v=r.querySelector("[data-axo-editorial-credit]"),g=document.getElementById("app");if(f){const y=document.importNode(f,!0);if(y.style.display="",a)a.replaceWith(y);else{const w=document.querySelector("[data-axo-editorial-credit]");let $,A;w?($=w.parentNode,A=w):g?($=g.parentNode,A=g.nextSibling):($=null,A=null),$?$.insertBefore(y,A):document.body.appendChild(y)}}else a&&a.remove();if(v){const y=document.importNode(v,!0);if(s)s.replaceWith(y);else{const w=document.querySelector("section.axo-extra-content");let $,A;w?($=w.parentNode,A=w.nextSibling):g?($=g.parentNode,A=g.nextSibling):($=null,A=null),$?$.insertBefore(y,A):document.body.appendChild(y)}}else s&&s.remove()}async function pt(){const e=await En();return kn(),e}async function En(){if(!u.ready)return;const e=Ce(),t=b("#app");He(),Ft(),Mi(e),Dt(),$n(),Cn(e[0]==="current-affairs"?e[1]||"index":null),Sn(e.length&&e[0]!=="updates"?window.location.pathname:null),Qa(),e[0]!=="mock-test"&&u.mock&&u.mock.timerId&&(yt(),u.mock=null,Xt()),e[0]!=="mock-test"&&at(!1),u.lang=q()?"as":"en",document.body.setAttribute("data-lang",u.lang);const a=document.querySelector(".desktop-lang-toggle a[hreflang]");if(a&&(e[0]==="mock-test"&&e[1]==="gk"||a.hasAttribute("data-gk-switch"))&&(a.href=ot()+location.search,a.toggleAttribute("data-gk-switch",e[0]==="mock-test"&&e[1]==="gk")),e.length===0)return Mn(t);if(e[0]==="category"){const s=u.categories.find(n=>n.id===e[1]);return s?e.length>=2&&e[2]?Tn(t,e):Pn(t,s):U(t)}if(e[0]==="topic"){const s=e.slice(1).join("/"),n=u.topicMap[s];return n?Ha(t,n):U(t)}if(["about","privacy","privacy-policy","terms","disclaimer","editorial-policy","editorial-team","sources","updates"].includes(e[0])){const s=e[0]==="privacy-policy"?"privacy":e[0];return zn(t,s)}if(e[0]==="contact")return Fn(t);if(e[0]==="trending")return Bn(t);if(!(rt(location.pathname)&&t.hasAttribute("data-railway-practice"))){if(e[0]==="previous-year")return wo(t,e);if(e[0]==="categories")return Gn(t);if(e[0]==="search")return Nn(t);if(e[0]==="downloads")return Wn(t);if(e[0]==="ebooks")return e[1]?Vn(t,e[1]):Un(t);if(e[0]==="exams")return e[1]&&e[2]&&e[3]&&e[4]?yo(t,e[1],e[2],e[3],e[4]):e[1]&&e[2]&&e[3]?xo(t,e[1],e[2],e[3]):e[1]&&e[2]?vo(t,e[1],e[2]):e[1]?ho(t,e[1]):ao(t);if(e[0]==="exam-wise-mock-test")return Po(t,e);if(e[0]==="current-affairs")return e[1]?to(t,e[1]):eo(t);if(e[0]==="leaderboard")return window.AXOLeaderboardUI?window.AXOLeaderboardUI.renderPage(t):U(t);if(e[0]==="submit")return Ao(t);if(e[0]==="mock-test")return qo(t,e);if(e[0]!=="short-notes"&&e[0]!=="download-app")return U(t)}}function Mn(e){const t=u.lang==="as",a=u.questionsTotal||u.topicIndex.reduce((r,p)=>r+(p.nQuestions||0),0)+(u.examQuestionTotal||0)+(u.caQuestionTotal||0)+(u.mockTotal||0),s=u.topicsTotal||u.topicIndex.length,n=u.pdfsTotal||pa,o=Ra(u.topicIndex).slice(0,typeof CONFIG<"u"?CONFIG.TRENDING_COUNT:6),i=t?{title:"আপোনাৰ হাতৰ মুঠিতে অসম পৰীক্ষাৰ প্ৰস্তুতি",sub:"প্ৰতিখন অসম প্ৰতিযোগিতামূলক পৰীক্ষাৰ বাবে বিনামূলীয়া মক টেষ্ট, পূৰ্ববৰ্ষৰ প্ৰশ্নপত্ৰ আৰু অধ্যয়ন টোকা",p1:`<b style="color:var(--ink,#0f172a);">axomexam</b> হৈছে অসম পৰীক্ষাৰ প্ৰাৰ্থীসকলৰ বাবে সজা এটা বিনামূলীয়া দ্বিভাষিক অধ্যয়ন মঞ্চ — আপুনি যিয়েই নামেৰে বিচাৰক, <b>axom exam</b>, <b>assam exam</b> বা <b>assamexam</b>। <b>ADRE</b> (অসম পোনপটীয়া নিযুক্তি পৰীক্ষা), <b>APSC</b>, <b>অসম আৰক্ষী</b> বা SSC আৰু ৰে'লৱেৰ দৰে কেন্দ্ৰীয় পৰীক্ষাৰ বাবে প্ৰস্তুতি লৈছে নেকি — ইয়াত আপুনি হাজাৰ হাজাৰ অনুশীলন প্ৰশ্ন, মক টেষ্ট আৰু পূৰ্ববৰ্ষৰ প্ৰশ্নপত্ৰ পাব, সকলো ইংৰাজী আৰু অসমীয়া দুয়ো ভাষাতে। বহু শিক্ষাৰ্থীয়ে <b>exam Assam</b> বা <b>exam Axom</b> (অসম পৰীক্ষা) বুলি বিচাৰে, আৰু <b>axomexam</b> য়ে প্ৰতিখন প্ৰধান অসম চৰকাৰী নিযুক্তি পৰীক্ষা ইয়াত সামৰি লোৱাটো নিশ্চিত কৰে।`,p2:"অসম সাধাৰণ জ্ঞান, অসম ইতিহাস আৰু অসম ভূগোলৰ পৰা ভাৰতীয় ৰাজনীতি, গণিত, যুক্তি, সাধাৰণ ইংৰাজী আৰু বিজ্ঞানলৈকে — প্ৰশ্নভঁৰাল বিষয় অনুসৰি সজোৱা হৈছে যাতে আপুনি বিষয়-বিষয়কৈ অনুশীলন কৰিব পাৰে। প্ৰতিটো প্ৰশ্নৰ সৈতে স্পষ্ট উত্তৰ আৰু ব্যাখ্যা আছে, আৰু প্ৰতিটো মক টেষ্ট প্ৰকৃত পৰীক্ষাৰ দৰেই লাইভ টাইমাৰত চলে — সম্পূৰ্ণ বিনামূলীয়া, কোনো পঞ্জীয়নৰ প্ৰয়োজন নাই।",p3:'এটা <a href="/as/mock-test" style="color:var(--primary,#2563eb); font-weight:700; text-decoration:underline;">বিনামূলীয়া মক টেষ্ট</a>ৰ পৰা আৰম্ভ কৰক, <a href="/previous-year" style="color:var(--primary,#2563eb); font-weight:700; text-decoration:underline;">পূৰ্ববৰ্ষৰ সমাধান কৰা প্ৰশ্নপত্ৰ</a> চাওক, বা অফলাইন অনুশীলনৰ বাবে <a href="/downloads" style="color:var(--primary,#2563eb); font-weight:700; text-decoration:underline;">PDF অধ্যয়ন টোকা</a> ডাউনলোড কৰক।',more:"অধিক পঢ়ক",less:"কম পঢ়ক",faqTitle:"সততে সোধা প্ৰশ্ন",faqSub:"axomexam ত অনুশীলনৰ বিষয়ে আপুনি জনা প্ৰয়োজনীয় সকলো",faq:[["axomexam ব্যৱহাৰ কৰিবলৈ বিনামূলীয়া নেকি?","হয়। axomexam সম্পূৰ্ণ বিনামূলীয়া। সকলো মক টেষ্ট, পূৰ্ববৰ্ষৰ সমাধান কৰা প্ৰশ্নপত্ৰ আৰু PDF টোকা পঞ্জীয়ন বা পৰিশোধ নোহোৱাকৈ উপলব্ধ।"],["axomexam য়ে কোন কোন পৰীক্ষা সামৰি লয়?","axomexam য়ে ADRE (অসম পোনপটীয়া নিযুক্তি পৰীক্ষা), APSC, অসম আৰক্ষী / SLPRB, DHS আৰু DME/DTE আদি অসম ৰাজ্যিক পৰীক্ষাৰ লগতে SSC (CGL, CHSL, GD) আৰু ৰে'লৱে (RRB NTPC, Group D)ৰ দৰে কেন্দ্ৰীয় পৰীক্ষাও সামৰি লয়।"],["প্ৰশ্নসমূহ ইংৰাজীৰ লগতে অসমীয়াতো উপলব্ধ নেকি?","হয়। axomexam ৰ প্ৰতিটো প্ৰশ্ন, উত্তৰ আৰু ব্যাখ্যা দ্বিভাষিক, গতিকে আপুনি অসমীয়া আৰু ইংৰাজী দুয়ো ভাষাতে অনুশীলন কৰিব পাৰে।"],["axomexam য়ে সময়বদ্ধ মক টেষ্ট আগবঢ়ায় নেকি?","হয়। axomexam ৰ মক টেষ্ট এটা লাইভ টাইমাৰত চলে আৰু প্ৰকৃত পৰীক্ষাৰ আৰ্হি অনুসৰণ কৰে, তাৎক্ষণিক ফলাফল আৰু উত্তৰৰ ব্যাখ্যাৰ সৈতে।"],["মই PDF টোকা আৰু পূৰ্ববৰ্ষৰ প্ৰশ্নপত্ৰ ডাউনলোড কৰিব পাৰিম নেকি?","হয়। PDF অধ্যয়ন টোকা, ই-বুক আৰু পূৰ্ববৰ্ষৰ সমাধান কৰা প্ৰশ্নপত্ৰ অফলাইন অনুশীলনৰ বাবে ডাউনলোড কৰিব পাৰি।"],["axomexam ত অনুশীলন কৰিবলৈ একাউণ্টৰ প্ৰয়োজন নেকি?","নাই। আপুনি একাউন্ট নবনোৱাকৈয়ে তৎক্ষণাত মক টেষ্ট আৰু প্ৰশ্ন অনুশীলন আৰম্ভ কৰিব পাৰে।"]]}:{title:"Assam Exam Preparation at Your Fingertips",sub:"Free mock tests, previous year papers & study notes for every Assam competitive exam",p1:'<b style="color:var(--ink,#0f172a);">axomexam</b> is a free bilingual study platform built for <b>Assam exam</b> aspirants — however you search for it, whether <b>axom exam</b>, <b>assam exam</b> or <b>assamexam</b>. Whether you are preparing for the <b>ADRE</b> (Assam Direct Recruitment Examination), <b>APSC</b>, <b>Assam Police</b>, or central exams like SSC and Railway, you will find thousands of practice questions, mock tests and previous year papers — all available in both English and Assamese. Many students look for the <b>exam Assam</b> or <b>exam Axom</b> (অসম পৰীক্ষা), and <b>axomexam</b> makes sure every major Assam government recruitment exam is covered here.',p2:"From Assam General Knowledge, Assam History and Assam Geography to Indian Polity, Mathematics, Reasoning, General English and Science, the question bank is organised subject-wise so you can practise topic by topic. Each question includes a clear answer and explanation, and every mock test runs on a live timer just like the real exam — completely free, with no registration needed.",p3:'Get started with a <a href="/mock-test" style="color:var(--primary,#2563eb); font-weight:700; text-decoration:underline;">free mock test</a>, go through the <a href="/previous-year" style="color:var(--primary,#2563eb); font-weight:700; text-decoration:underline;">previous year solved papers</a>, or download <a href="/downloads" style="color:var(--primary,#2563eb); font-weight:700; text-decoration:underline;">PDF study notes</a> for offline practice.',more:"Read More",less:"Read Less",faqTitle:"Frequently Asked Questions",faqSub:"Everything you need to know about practising on axomexam",faq:[["Is axomexam free to use?","Yes. axomexam is completely free. All mock tests, previous year solved papers and PDF notes are available without registration or payment."],["Which exams does axomexam cover?","axomexam covers Assam state exams such as ADRE (Assam Direct Recruitment Examination), APSC, Assam Police / SLPRB, DHS and DME/DTE, as well as central exams including SSC (CGL, CHSL, GD) and Railway (RRB NTPC, Group D)."],["Are the questions available in Assamese as well as English?","Yes. Every question, answer and explanation on axomexam is bilingual, so you can practise in both Assamese and English."],["Does axomexam provide timed mock tests?","Yes. axomexam mock tests run on a live timer and follow the real exam pattern, with instant results and answer explanations."],["Can I download PDF notes and previous year papers?","Yes. PDF study notes, e-books and previous year solved papers can be downloaded for offline practice."],["Do I need an account to practise on axomexam?","No. You can start practising mock tests and questions immediately without creating an account."]]};e.innerHTML=`
      <section class="hero reveal visible">
        <div class="hero-content">
          <a class="hero-badge" href="${E("/mock-test")}">
            <svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 3 14h7l-1 8 10-12h-7l1-8z"/></svg>
            ${C("hero.daily")} • ADRE 3.0 / RRB
          </a>
          <h1>${C("hero.title")||"Crack Assam Competitive Exams with Bilingual Q&A & PDF Notes"}</h1>
          <p class="sub">${C("hero.sub")||"Practice thousands of questions for Assam competitive exams and download printable PDF notes in both Assamese and English — for ADRE 3.0, APSC, Assam Police, SSC, Railway & more."}</p>
          <div class="hero-stats">
            <div class="stat"><b id="stat-total-questions">${a.toLocaleString()}+</b><span>${C("stat.questions")}</span></div>
            <div class="stat"><b id="stat-total-topics">${s.toLocaleString()}+</b><span>${C("stat.topics")}</span></div>
            <div class="stat"><b id="stat-total-pdfs">${n}+</b><span>${C("stat.pdfs")}</span></div>
          </div>
        </div>
        ${qn()}
      </section>

      <section class="section feat-sec">
        <div class="section-head reveal">
          <div>
            <h2>${t?"সুবিধাসমূহ":"Features"}</h2>
            <p class="sec-sub">${t?"আৰম্ভ কৰিবলৈ এটা বিকল্প বাছনি কৰক":"Quick ways to start your preparation"}</p>
          </div>
        </div>
        <div class="feat-grid">
          <a class="feat-card feat-new reveal" href="${I()}" style="--fc:#8b5cf6">
            <span class="feat-new-badge"><span class="fnb-dot"></span>${t?"নতুন":"NEW"}</span>
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg></span>
            <span class="feat-body"><b>${t?"বিনামূলীয়া পৰীক্ষা-বহী":"Free Exam Books"}</b><span>${t?"পৰীক্ষা-ভিত্তিক প্ৰস্তুতি":"Exam-wise preparation"}</span></span>
          </a>
          <a class="feat-card feat-new reveal" href="${E("/exam-wise-mock-test")}" style="--fc:#6366f1">
            <span class="feat-new-badge"><span class="fnb-dot"></span>${t?"নতুন":"NEW"}</span>
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></span>
            <span class="feat-body"><b>${t?"পৰীক্ষা-ভিত্তিক মক টেষ্ট":"Exam-wise Mock Test"}</b><span>${t?"অসম আৰক্ষী, ADRE, APSC আৰু TET":"Assam Police, ADRE, APSC & TET"}</span></span>
          </a>
          <a class="feat-card feat-new reveal" href="/short-notes" style="--fc:#0d9488">
            <span class="feat-new-badge"><span class="fnb-dot"></span>${t?"নতুন":"NEW"}</span>
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/><path d="M8 7h8M8 11h5"/></svg></span>
            <span class="feat-body"><b>${t?"চমু টোকা":"Short Notes"}</b><span>${t?"বিষয়ভিত্তিক এক-পৃষ্ঠাৰ পুনৰালোচনা":"One-page revision by subject"}</span></span>
          </a>
          <a class="feat-card reveal" href="/categories/" style="--fc:#4f46e5">
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg></span>
            <span class="feat-body"><b>${t?"বিনামূলীয়াকৈ অনুশীলন আৰম্ভ কৰক":"Free Practicing"}</b><span>${t?"বিষয়ভিত্তিক প্ৰশ্ন অনুশীলন":"Practice Q&A by subject"}</span></span>
          </a>
          <a class="feat-card reveal" href="${E("/mock-test")}" style="--fc:#0ea5e9">
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5"/><path d="M9 2h6"/></svg></span>
            <span class="feat-body"><b>${t?"বিনামূলীয়াকৈ মক টেষ্ট দিয়ক":"Free Mock Test"}</b><span>${t?"সময়বদ্ধ পৰীক্ষা-ধৰণৰ টেষ্ট":"Timed exam-pattern tests"}</span></span>
          </a>
          <a class="feat-card reveal" href="/previous-year" style="--fc:#10b981">
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg></span>
            <span class="feat-body"><b>${t?"পূৰ্ববৰ্তী বছৰৰ প্ৰশ্ন":"Previous Year Questions"}</b><span>${t?"পূৰ্বৰ প্ৰশ্নপত্ৰসমূহ":"Solved past papers"}</span></span>
          </a>
          <a class="feat-card feat-new reveal" href="${t?"/as/map":"/map"}" data-axo-full-load style="--fc:#16a34a">
            <span class="feat-new-badge"><span class="fnb-dot"></span>${t?"নতুন":"NEW"}</span>
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/><path d="M15 5.764v15"/><path d="M9 3.236v15"/></svg></span>
            <span class="feat-body"><b>${t?"অসম মেপ":"Assam Map"}</b><span>${t?"জিলা, নদী আৰু সীমা":"Districts, rivers &amp; borders"}</span></span>
          </a>
          <a class="feat-card feat-new reveal" href="${t?"/as/solar-system/":"/solar-system/"}" data-axo-full-load style="--fc:#4338ca">
            <span class="feat-new-badge"><span class="fnb-dot"></span>${t?"নতুন":"NEW"}</span>
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="6"/><ellipse cx="12" cy="12" rx="10.5" ry="4.2" transform="rotate(-24 12 12)"/></svg></span>
            <span class="feat-body"><b>${t?"3D সৌৰজগত":"3D Solar System"}</b><span>${t?"গ্ৰহ, কক্ষপথ আৰু লাইভ জুম":"Planets, orbits &amp; live zoom"}</span></span>
          </a>
          <a class="feat-card reveal" href="/current-affairs" style="--fc:#ef4444">
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 6h13a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6z"/><path d="M4 6V5a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/><path d="M8 10h6"/><path d="M8 13h6"/><path d="M8 16h3"/></svg></span>
            <span class="feat-body"><b>${t?"বিনামূলীয়া চলিত ঘটনাৱলী":"Free Current Affairs"}</b><span>${t?"আপডেট: 1 অক্টোবৰ 2026 • দৈনিক প্ৰশ্ন আৰু ব্যাখ্যা":"Updated: 1 October 2026 • Q&A with answers"}</span></span>
          </a>
          <a class="feat-card reveal" href="/category/articles" style="--fc:#e11d48">
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-2 2Z"/><path d="M18 14h-8M15 18h-5M10 6h8v4h-8z"/></svg></span>
            <span class="feat-body"><b>${t?"বিনামূলীয়া সবিশেষ প্ৰবন্ধ":"Free Detailed Articles"}</b><span>${t?"অধ্যয়ন প্ৰবন্ধ":"Study articles"}</span></span>
          </a>
          <a class="feat-card reveal" href="/downloads" style="--fc:#0d9488">
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="M7 10l5 5 5-5"/><path d="M12 15V3"/></svg></span>
            <span class="feat-body"><b>${t?"বিনামূলীয়া PDF টোকা":"Free PDF Notes"}</b><span>${t?"প্ৰিন্ট কৰিব পৰা PDF নোট":"Printable PDF notes"}</span></span>
          </a>
          <a class="feat-card reveal" href="/ebooks" style="--fc:#f59e0b">
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4h6a4 4 0 0 1 4 4v12a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v12a3 3 0 0 1 3-3h7z"/></svg></span>
            <span class="feat-body"><b>${t?"বিনামূলীয়া ই-বুক":"Free eBooks"}</b><span>${t?"যিকোনো সময়ত অনলাইন পঢ়ক":"Read online, anytime"}</span></span>
          </a>
          <a class="feat-card reveal" href="${t?"/as/download-app/":"/download-app/"}" data-axo-full-load style="--fc:#16a34a">
            <span class="feat-ico feat-ico-app"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2" width="10" height="20" rx="2.2"/><path d="M12 7v7"/><path d="m9.5 11.5 2.5 2.5 2.5-2.5"/></svg></span>
            <span class="feat-body"><b>${t?"এণ্ড্ৰইড এপ ডাউনলোড":"Android App"}</b><span>APK • v2.6 • 1.68 MB</span></span>
          </a>
          <a class="feat-card feat-new reveal" href="/leaderboard" style="--fc:#d97706">
            <span class="feat-new-badge"><span class="fnb-dot"></span>${t?"নতুন":"NEW"}</span>
            <span class="feat-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 21h8"/><path d="M12 17v4"/><path d="M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M7 5H4v2a3 3 0 0 0 3 3"/><path d="M17 5h3v2a3 3 0 0 1-3 3"/></svg></span>
            <span class="feat-body"><b>${C("nav.leaderboard")}</b><span>${t?"সকলো বিষয়ৰ শীৰ্ষ স্ক'ৰ":"Top scores across subjects"}</span></span>
          </a>
        
        </div>
        <style>
          .feat-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; }
          .feat-card { position: relative; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 12px; padding: 20px 16px; border-radius: 18px; border: 1px solid var(--line); background: radial-gradient(140% 140% at 100% 0%, color-mix(in srgb, var(--fc) 13%, transparent), transparent 58%), linear-gradient(180deg, var(--bg), var(--bg-soft)); box-shadow: var(--card-shadow); overflow: hidden; isolation: isolate; transition: transform .28s cubic-bezier(.22, .61, .36, 1), box-shadow .28s, border-color .28s; }
          .feat-card::before { content: ""; position: absolute; inset: 0; border-radius: inherit; padding: 1px; background: linear-gradient(135deg, color-mix(in srgb, var(--fc) 78%, transparent), transparent 46%, color-mix(in srgb, var(--fc) 45%, transparent)); -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); -webkit-mask-composite: xor; mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); mask-composite: exclude; opacity: 0; transition: opacity .28s; pointer-events: none; }
          .feat-card::after { content: ""; position: absolute; top: 0; bottom: 0; left: -120%; width: 55%; background: linear-gradient(100deg, transparent, color-mix(in srgb, var(--fc) 26%, transparent), transparent); transform: skewX(-18deg); transition: left .75s cubic-bezier(.22, .61, .36, 1); pointer-events: none; }
          .feat-card:hover { transform: translateY(-6px); border-color: color-mix(in srgb, var(--fc) 42%, var(--line)); box-shadow: 0 20px 42px -20px color-mix(in srgb, var(--fc) 60%, transparent), var(--card-shadow-hover); }
          .feat-card:hover::before { opacity: 1; }
          .feat-card:hover::after { left: 145%; }
          .feat-card:active { transform: translateY(-2px) scale(.99); }
          .feat-ico { flex: 0 0 auto; width: 50px; height: 50px; border-radius: 15px; display: grid; place-items: center; color: #fff; background: linear-gradient(145deg, color-mix(in srgb, var(--fc) 82%, #fff), var(--fc) 52%, color-mix(in srgb, var(--fc) 68%, #000)); box-shadow: 0 12px 24px -12px color-mix(in srgb, var(--fc) 90%, transparent), inset 0 1px 0 rgba(255, 255, 255, .4); transition: transform .28s cubic-bezier(.22, .61, .36, 1), box-shadow .28s; }
          .feat-new-badge { position: absolute; top: 8px; right: 8px; z-index: 2; display: inline-flex; align-items: center; gap: 5px; padding: 3px 8px 3px 7px; border-radius: 999px; font-size: .58rem; font-weight: 800; letter-spacing: .8px; text-transform: uppercase; color: #fff; background: linear-gradient(120deg, #ff4d6d, #f43f5e 46%, #d90429); box-shadow: 0 6px 16px -6px rgba(217, 4, 41, .85), inset 0 1px 0 rgba(255, 255, 255, .45); animation: fnbPulse 1.9s ease-in-out infinite; }
          .feat-new-badge .fnb-dot { width: 5px; height: 5px; border-radius: 50%; background: #fff; box-shadow: 0 0 0 0 rgba(255, 255, 255, .75); animation: fnbDot 1.9s ease-out infinite; }
          .feat-card:hover .feat-new-badge { animation-play-state: paused; transform: scale(1.06); }
          @keyframes fnbPulse { 0%, 100% { box-shadow: 0 6px 16px -6px rgba(217, 4, 41, .85), inset 0 1px 0 rgba(255, 255, 255, .45), 0 0 0 0 rgba(244, 63, 94, .5); } 50% { box-shadow: 0 8px 20px -6px rgba(217, 4, 41, .95), inset 0 1px 0 rgba(255, 255, 255, .55), 0 0 0 6px rgba(244, 63, 94, 0); } }
          @keyframes fnbDot { 0% { box-shadow: 0 0 0 0 rgba(255, 255, 255, .8); } 70%, 100% { box-shadow: 0 0 0 5px rgba(255, 255, 255, 0); } }
          @media (prefers-reduced-motion: reduce) { .feat-new-badge, .feat-new-badge .fnb-dot { animation: none; } }
          .feat-card:hover .feat-ico { transform: scale(1.07) rotate(-4deg); box-shadow: 0 16px 30px -12px color-mix(in srgb, var(--fc) 95%, transparent), inset 0 1px 0 rgba(255, 255, 255, .5); }
          .feat-ico svg { width: 23px; height: 23px; }
          .feat-ico-app { position: relative; overflow: hidden; border-radius: 14px; background: linear-gradient(150deg, #4ade80, #22c55e 42%, #15803d); box-shadow: 0 12px 24px -12px rgba(22, 163, 74, .95), inset 0 1px 0 rgba(255, 255, 255, .55), inset 0 -8px 16px -8px rgba(0, 0, 0, .28); }
          .feat-ico-app::before { content: ""; position: absolute; inset: 2px 2px auto; height: 46%; border-radius: 12px 12px 50% 50%; background: linear-gradient(180deg, rgba(255, 255, 255, .4), transparent); pointer-events: none; }
          .feat-ico-app::after { content: ""; position: absolute; right: -9px; bottom: -9px; width: 26px; height: 26px; border-radius: 50%; background: rgba(255, 255, 255, .18); pointer-events: none; }
          .feat-ico-app svg { position: relative; z-index: 1; width: 26px; height: 26px; filter: drop-shadow(0 1px 1px rgba(0, 0, 0, .2)); }
          .feat-body { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 3px; min-width: 0; }
          .feat-body b { font-size: .98rem; font-weight: 700; letter-spacing: -.2px; color: var(--ink); }
          .feat-body span { font-size: .775rem; line-height: 1.35; color: var(--ink-faint); }
          @media (max-width: 640px) {
            .feat-grid { grid-template-columns: 1fr 1fr; gap: 12px; }
            .feat-card { gap: 9px; padding: 16px 12px; border-radius: 16px; min-height: 118px; }
            .feat-ico { width: 44px; height: 44px; border-radius: 13px; }
            .feat-ico svg { width: 21px; height: 21px; }
            .feat-body b { font-size: .9rem; }
            .feat-body span { font-size: .71rem; }
          }
        </style>
      </section>

      <section class="section">
        <div class="section-head reveal">
          <div>
            <h2>${C("home.categories")}</h2>
            <p class="sec-sub">${C("home.categories.sub")}</p>
          </div>
        </div>
        <div class="cat-grid">
          ${Aa().map((r,p)=>{const h=O(r.id);return`
              <a class="cat-card reveal" href="/category/${r.id}" data-cat="${r.id}" style="--cat:${h}" data-delay="${p*60}">
                <span class="cat-ico">${be(r.id)}</span>
                <span class="cat-meta">
                  ${fa(r.name)}
                  <span><span class="cat-count">${Re(r)}</span> ${r.id==="study-guides"?t?"টা গাইড":"Guides":C("cat.topics")}</span>
                </span>
              </a>`}).join("")}
        </div>
        <style>
          @media (min-width: 544px) and (max-width: 799px) {
            .cat-card[data-cat="articles"] { grid-column: 2; }
          }
        </style>
      </section>

      <section class="section" style="padding-bottom: 40px;">
        <div class="section-head reveal">
          <div>
            <h2>${C("home.trending")}</h2>
            <p class="sec-sub">${C("home.trending.sub")}</p>
          </div>
          <a class="see-all" href="/trending">${C("see.all")}</a>
        </div>
        <div class="trend-grid">
          ${o.map((r,p)=>`
            <a class="topic-card reveal" href="/topic/${r.path}" style="--cat:${O(r.cat.id)}" data-delay="${p*50}">
              <span class="topic-ico">${Ae(r.topic.id,r.cat.id)}</span>
              <span class="rank">${p+1}</span>
              <span style="display:flex; flex-direction:column; gap:2px;">
                <span style="font-weight:600; font-size:0.91rem; color:var(--ink,#0f172a);">${c(x(r.title))}</span>
                <span id="trend-count-${r.path.replace(/\//g,"-")}">${c(x(r.cat.name))} • ${r.cat.id==="study-guides"?t?"পঢ়ক →":"Read Guide →":`${r.nQuestions||0} ${C("topic.questions")}`}</span>
              </span>
              <span class="trend-flame">
                <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#f97316" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/></svg>
              </span>
            </a>`).join("")}
        </div>
      </section>

      <section class="section start-sec">
        <div class="section-head reveal">
          <div>
            <h2>${t?"অসম পৰীক্ষাৰ প্ৰস্তুতি আৰম্ভ কৰক":"Start Your Assam Exam Preparation"}</h2>
            <p class="sec-sub">${t?"axomexam ত নতুন? অধ্যয়ন পুথিভঁৰাল কেনেকৈ সজোৱা হৈছে আৰু ক'ৰপৰা আৰম্ভ কৰিব, তলত চাওক":"New to axomexam? Here is how the study library is organised and where to begin"}</p>
          </div>
        </div>
        <div class="start-grid">
          ${[{href:I()+"/",t:t?"আপোনাৰ পৰীক্ষা বাছনি কৰক":"Pick your exam",d:t?"আপুনি যি নিযুক্তিৰ বাবে প্ৰস্তুতি লৈছে সেইটো বাছনি কৰক — ADRE 3.0 গ্ৰেড III বা IV, APSC CCE, অসম আৰক্ষী AB আৰু UB বা SI, DHS আৰু DME, গুৱাহাটী উচ্চ ন্যায়ালয়, SSC বা ৰে'লৱে — আৰু সেই পত্ৰখনৰ পাঠ্যক্ৰম অনুসৰি বিষয়ৰ তালিকা অনুসৰণ কৰক।":"Choose the recruitment you are targeting — ADRE 3.0 Grade III or Grade IV, APSC CCE, Assam Police AB and UB or SI, DHS and DME, Guwahati High Court, SSC or Railway — and follow the syllabus-wise subject list for that paper.",cta:t?"পৰীক্ষা আৰু পাঠ্যক্ৰম চাওক &rarr;":"Browse exams and syllabus →"},{href:"/categories/",t:t?"বিষয়ভিত্তিক অধ্যয়ন কৰক":"Study topic by topic",d:t?"প্ৰশ্নভঁৰাল বিষয় আৰু উপ-বিষয় অনুসৰি সজোৱা হৈছে: অসম সাধাৰণ জ্ঞান, ইতিহাস, ভূগোল, ৰাজনীতি, গণিত, সাধাৰণ বিজ্ঞান, যুক্তি, সাধাৰণ ইংৰাজী আৰু কম্পিউটাৰ। প্ৰতিটো বিষয়ৰ পৃষ্ঠাত টোকা, প্ৰশ্ন আৰু প্ৰতিটো উত্তৰৰ ব্যাখ্যা আছে।":"The question bank is organised by subject and sub-topic: Assam General Knowledge, History, Geography, Polity, Mathematics, General Science, Reasoning, General English and Computer Awareness. Each topic page carries the notes, the questions and a worked explanation for every answer.",cta:t?"সকলো বিষয় চাওক &rarr;":"See all subjects →"},{href:E("/mock-test/"),t:t?"সময়বদ্ধ মক টেষ্ট দিয়ক":"Attempt timed mock tests",d:t?"প্ৰতিটো মক টেষ্ট এটা লাইভ কাউণ্টডাউনত চলে আৰু প্ৰকৃত প্ৰশ্নপত্ৰৰ আৰ্হি অনুসৰণ কৰে, তাৎক্ষণিক ফলাফল আৰু উত্তৰ পৰ্যালোচনাৰ সৈতে। এটা ছেট দিয়ক, হেৰুওৱা প্ৰশ্নৰ ব্যাখ্যা পঢ়ক, তাৰ পিছত কেইদিনমানৰ পিছত পুনৰ চেষ্টা কৰক।":"Every mock test runs on a live countdown and follows the real paper pattern, with instant results and an answer review. Attempt a set, read the explanations for the questions you miss, then re-attempt it after a few days.",cta:t?"মক টেষ্ট দিয়ক &rarr;":"Take a mock test →"},{href:"/downloads/",t:t?"PDF টোকাৰে পুনৰাবৃত্তি কৰক":"Revise with PDF notes",d:t?"প্ৰিণ্ট কৰিব পৰা PDF টোকা, ই-বুক আৰু পূৰ্ববৰ্তী বছৰৰ সমাধান কৰা প্ৰশ্নপত্ৰ ডাউনলোড কৰক যাতে আপুনি অফলাইনত পুনৰাবৃত্তি কৰিব পাৰে। axomexam.in ত সকলো বিনামূলীয়া, দ্বিভাষিক আৰু একাউণ্ট বা লগইনৰ প্ৰয়োজন নাই।":"Download the printable PDF notes, e-books and previous year solved papers so you can revise offline. Everything on axomexam.in is free, bilingual and needs no account or login.",cta:t?"PDF টোকা লওক &rarr;":"Get PDF notes →"}].map((r,p)=>`
          <div class="start-card reveal" data-delay="${p*60}">
            <span class="start-num">${p+1}</span>
            <b>${r.t}</b>
            <p>${r.d}</p>
            <a href="${r.href}">${r.cta}</a>
          </div>`).join("")}
        </div>
        <style>
          .start-sec .start-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(238px,1fr)); gap:16px; }
          .start-card { display:flex; flex-direction:column; gap:9px; padding:20px; background:var(--card-bg,#fff); border:1px solid var(--border,#e2e8f0); border-radius:var(--radius,14px); box-shadow:var(--card-shadow,0 1px 2px rgba(15,23,42,.06), 0 8px 24px -12px rgba(15,23,42,.12)); transition:transform .22s cubic-bezier(.4,0,.2,1), box-shadow .22s, border-color .22s; }
          .start-card:hover { transform:translateY(-4px); box-shadow:var(--card-shadow-hover,0 2px 4px rgba(15,23,42,.08), 0 16px 40px -16px rgba(79,70,229,.28)); border-color:var(--primary,#4f46e5); }
          .start-num { width:34px; height:34px; flex:0 0 auto; display:grid; place-items:center; border-radius:10px; font-weight:800; font-size:.95rem; color:#fff; background:var(--grad,linear-gradient(135deg,#4f46e5,#7c3aed 55%,#22d3ee 130%)); }
          .start-card b { font-size:1rem; letter-spacing:-.2px; color:var(--ink,#0f172a); }
          .start-card p { margin:0; font-size:.88rem; line-height:1.65; color:var(--ink-soft,#475569); }
          .start-card a { margin-top:auto; font-size:.86rem; font-weight:700; color:var(--primary,#4f46e5); }
          .start-card a:hover { text-decoration:underline; }
        </style>
      </section>

      <section class="section" style="padding-bottom:40px;">
        <div class="section-head reveal">
          <div>
            <h2>${i.title}</h2>
            <p class="sec-sub">${i.sub}</p>
          </div>
        </div>
        <style>
          .seo-read-more { display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden; }
          .seo-read-more.expanded { display:block; -webkit-line-clamp:unset; }
        </style>
        <div style="max-width:860px; margin:0 auto; background:var(--card-bg,#fff); border:1px solid var(--border,#e2e8f0); border-radius:18px; padding:26px 28px; box-shadow:0 6px 20px -8px rgba(15,23,42,0.06); text-align:left;">
          <div class="seo-read-more" id="seo-read-more">
            <p style="font-size:0.97rem; line-height:1.8; color:var(--ink-soft,#334155); margin:0 0 14px 0;">${i.p1}</p>
            <p style="font-size:0.97rem; line-height:1.8; color:var(--ink-soft,#334155); margin:0 0 14px 0;">${i.p2}</p>
            <p style="font-size:0.97rem; line-height:1.8; color:var(--ink-soft,#334155); margin:0;">${i.p3}</p>
          </div>
          <button id="seo-read-more-btn" type="button" style="margin-top:14px; padding:8px 18px; border-radius:99px; font-weight:800; font-size:0.85rem; cursor:pointer; color:var(--primary,#2563eb); background:var(--primary-soft,#eff6ff); border:1px solid var(--border,#cbd5e1);">${i.more}</button>
        </div>
      </section>

      <section class="section" style="padding-bottom:40px;">
        <div class="section-head reveal">
          <div>
            <h2>${i.faqTitle}</h2>
            <p class="sec-sub">${i.faqSub}</p>
          </div>
        </div>
        <div style="max-width:860px; margin:0 auto; text-align:left;">
          ${i.faq.map(([r,p])=>`
          <details style="border:1px solid var(--border,#e2e8f0); border-radius:14px; padding:16px 20px; margin-bottom:12px; background:var(--card-bg,#fff);">
            <summary style="cursor:pointer; font-weight:700; color:var(--ink,#0f172a);">${r}</summary>
            <p style="margin:10px 0 0; color:var(--ink-soft,#334155); line-height:1.8;">${p}</p>
          </details>`).join("")}
        </div>
      </section>`;const l=b("#seo-read-more-btn");l&&l.addEventListener("click",()=>{const r=b("#seo-read-more");if(!r)return;const p=r.classList.contains("expanded");r.classList.toggle("expanded",!p),l.textContent=p?i.more:i.less}),H(),mo(),us()}function qn(){const e=typeof CONFIG<"u"&&CONFIG.MOCK&&CONFIG.MOCK.EXAM_NAME||"ADRE / Assam Police",t=new Date(typeof CONFIG<"u"&&CONFIG.MOCK&&CONFIG.MOCK.EXAM_DATE||"2026-12-31").getTime(),a=Date.now(),s=t>a?Math.max(0,Math.ceil((t-a)/864e5)):0;return`
      <div class="hero-visual">
        <div class="countdown-ring">
          <svg viewBox="0 0 120 120" aria-hidden="true">
            <circle class="ring-bg" cx="60" cy="60" r="50"></circle>
            <circle class="ring-fg" cx="60" cy="60" r="50" stroke-dashoffset="${(314*(1-(t>a?Math.min(1,s/365):0))).toFixed(1)}"></circle>
          </svg>
          <div class="ring-center">
            <span class="ring-num">${s}</span>
            <span class="ring-label">${d("hero.days")}</span>
            <span class="ring-label">${c(e)}</span>
          </div>
        </div>
        <span class="float-chip c1"><span class="dot"></span>ADRE</span>
        <span class="float-chip c2"><span class="dot"></span>GK & Math</span>
        <span class="float-chip c3"><span class="dot"></span>Assam Police</span>
      </div>`}function Ra(e){return e.slice().sort((t,a)=>!!t.extra!=!!a.extra?t.extra?-1:1:t.popularity!==a.popularity?a.popularity-t.popularity:(a.nQuestions||0)-(t.nQuestions||0))}function Pn(e,t){const a=t.subcategories||t.sections||[],s=t.topics||[],n=t.id==="articles";e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="/">${d("breadcrumb.home")}</a>
          <span class="bc-sep">/</span><span>${c(x(t.name))}</span>
        </nav>
        <h1>${c(x(t.name))}</h1>
        <p class="page-desc">${c(x(t.description))||c(x(t.name))}</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        ${a.length?`
          <div class="sub-grid">
            ${a.map((r,p)=>{const h=!n&&!(r.sections&&r.sections.length)&&!(r.topics&&r.topics.length),m=h?u.topicMap[`${t.id}/${r.id}`]:null,f=n?`/category/${t.id}/${r.id}/read`:h?`/topic/${t.id}/${r.id}`:`/category/${t.id}/${r.id}`,v=n?u.uiLang==="as"?"প্ৰবন্ধ পঢ়ক →":"Read Articles →":h?`<span id="count-${m?m.path.replace(/\//g,"-"):`${t.id}-${r.id}`}">${m&&m.nQuestions>0?`${m.nQuestions} ${d("topic.questions")}`:d("btn.practice")}</span>`:`${(r.sections?r.sections.length:0)||(r.topics?r.topics.length:0)} ${r.sections?d("cat.subsections"):d("cat.topics")}`;return`
              <a class="sub-card reveal" href="${f}" style="--cat:${O(t.id)}" data-delay="${p*50}">
                <span class="sub-ico">${Ae(r.id,t.id)}</span>
                <span style="display:flex; flex-direction:column; gap:2px; text-align:left;">
                  ${Lt(r.name,"0.94rem")}
                  <span style="font-size:0.75rem; font-weight:${n?"700":"400"}; color:${n?O(t.id):"var(--ink-soft,#64748b)"};">${v}</span>
                </span>
              </a>`}).join("")}
          </div>`:s.length?Ht(t,null,null,s):jt()}
      </section>`,H();const i=u.topicIndex.filter(r=>r.cat&&r.cat.id===t.id).reduce((r,p)=>r+(p.nQuestions||0),0),l=a.map(r=>({name:x(r.name),count:r.sections&&r.sections.length||r.topics&&r.topics.length||0}));V(e,{id:t.id,name:x(t.name),count:a.length,total:i,h2:x(t.name)+" preparation for Assam exams",items:l})}function Tn(e,t){const a=u.categories.find(p=>p.id===t[1]),s=(a.subcategories||a.sections||[]).find(p=>p.id===t[2]);if(!s)return U(e);if(a.id==="articles")return In(e,a,s);if(t[3]){const p=(s.sections||[]).find(h=>h.id===t[3]);return p?Ln(e,a,s,p):U(e)}if(!(s.sections&&s.sections.length)&&!(s.topics&&s.topics.length)){const p=u.topicMap[`${a.id}/${s.id}`];if(p)return Ha(e,p)}const n=s.sections,o=s.topics;e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="/">${d("breadcrumb.home")}</a>
          <span class="bc-sep">/</span>
          <a href="/category/${a.id}">${c(x(a.name))}</a>
          <span class="bc-sep">/</span><span>${c(x(s.name))}</span>
        </nav>
        <h1>${c(x(s.name))}</h1>
        <p class="page-desc">${c(x(s.description))||""}</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        ${n&&n.length?`
          <div class="sub-grid">
            ${n.map((p,h)=>`
              <a class="sub-card reveal" href="/category/${a.id}/${s.id}/${p.id}" style="--cat:${O(a.id)}" data-delay="${h*50}">
                <span class="sub-ico">${Ae(p.id,a.id)}</span>
                <span style="display:flex; flex-direction:column; gap:2px; text-align:left;">
                  ${Lt(p.name,"0.94rem")}
                  <span style="font-size:0.75rem; color:var(--ink-soft,#64748b);">${(p.topics||[]).length} ${d("cat.topics")}</span>
                </span>
              </a>`).join("")}
          </div>`:o&&o.length?Ht(a,s,null,o):jt()}
      </section>`,H();const l=u.topicIndex.filter(p=>p.cat&&p.cat.id===a.id&&p.sub&&p.sub.id===s.id).reduce((p,h)=>p+(h.nQuestions||0),0),r=(n&&n.length?n:o||[]).map(p=>({name:x(p.name),count:p.topics&&p.topics.length||0}));V(e,{id:s.id,name:x(s.name),count:r.length,total:l,h2:x(s.name)+" - topics and practice questions",items:r})}function Ln(e,t,a,s){e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="/">${d("breadcrumb.home")}</a>
          <span class="bc-sep">/</span>
          <a href="/category/${t.id}">${c(x(t.name))}</a>
          <span class="bc-sep">/</span>
          <a href="/category/${t.id}/${a.id}">${c(x(a.name))}</a>
          <span class="bc-sep">/</span><span>${c(x(s.name))}</span>
        </nav>
        <h1>${c(x(s.name))}</h1>
        <p class="page-desc">${c(x(s.description))||""}</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        ${Ht(t,a,s,s.topics||[])}
      </section>`,H();const o=u.topicIndex.filter(i=>i.cat&&i.cat.id===t.id&&i.sub&&i.sub.id===a.id&&i.section&&i.section.id===s.id).reduce((i,l)=>i+(l.nQuestions||0),0);V(e,{id:s.id,name:x(s.name),count:(s.topics||[]).length,total:o,h2:x(s.name)+" - practice questions and revision",items:(s.topics||[]).map(i=>({name:x(i.name),count:(u.topicMap[[t.id,a.id,s.id,i.id].join("/")]||{}).nQuestions||0,unit:"questions"}))})}function Ht(e,t,a,s){if(!s.length)return jt();const n=e.id==="study-guides",o=u.uiLang==="as"?"পঢ়ক (Read Guide) →":"Read Guide →";return`
      <div class="sub-grid">
        ${s.map((i,l)=>{const r=[e.id,t?t.id:"",a?a.id:""].filter(Boolean).concat([i.id]).join("/"),p=u.topicMap[r],h=p&&p.nQuestions>0?p.nQuestions:(i.questions||[]).length,m=n?o:h>0?`${h} ${d("topic.questions")}`:d("btn.practice");return`
            <a class="sub-card reveal" href="/topic/${r}" style="--cat:${O(e.id)}" data-delay="${l*50}">
              <span class="sub-ico">${Ae(i.id,e.id)}</span>
              <span style="display:flex; flex-direction:column; gap:2px; text-align:left;">
                ${Lt(i.name,"0.91rem")}
                <span id="count-${r.replace(/\//g,"-")}" style="${n?"color:var(--primary,#2563eb); font-weight:700;":""}">${m}</span>
              </span>
            </a>`}).join("")}
      </div>`}function jt(){return`<div class="qa-empty"><div class="big">
      <svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 13V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h7"/><path d="M9 9h6"/><path d="M9 13h4"/><path d="m15 16 2 2 4-4"/></svg>
    </div><p>${d("search.noresult")}</p></div>`}async function In(e,t,a){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`;let s=null;try{s=await API.getArticles(a.id)}catch{s=null}if(!s||!(s.articles||s.questions||[]).length){const o=u.lang==="as";e.innerHTML=`
        <div class="page-head" style="text-align:center; max-width:720px; margin:0 auto; padding:40px 16px; box-sizing:border-box;">
          <h1>${c(x(a.name))}</h1>
          <p class="page-desc" style="margin:12px auto 0 auto; text-align:center;">${o?"এতিয়ালৈকে ইয়াত কোনো প্ৰবন্ধ যোগ কৰা হোৱা নাই।":"No articles have been added here yet."}</p>
          <div style="margin-top:20px;"><a class="btn btn-accent" href="/category/${t.id}">${o?"পিছলৈ যাওক":"Go Back"}</a></div>
        </div>`;return}const n={path:`articles/${a.id}`,cat:t,sub:a,section:null,topic:{id:a.id,title:s&&s.title||a.name,description:s&&s.description||a.description||{},questions:s&&(s.articles||s.questions)||[]}};ja(e,n)}function Da(e){const t=[`<a href="/">${d("breadcrumb.home")}</a>`];return t.push(`<a href="/category/${e.cat.id}">${c(x(e.cat.name))}</a>`),e.sub&&t.push(`<a href="/category/${e.cat.id}/${e.sub.id}">${c(x(e.sub.name))}</a>`),e.section&&t.push(`<a href="/category/${e.cat.id}/${e.sub?e.sub.id+"/":""}${e.section.id}">${c(x(e.section.name))}</a>`),t.map((a,s)=>(s?'<span class="bc-sep">/</span>':"")+a).join("")}function ut(e){const t=u.lang==="as";e.innerHTML='<section class="section"><div class="container"><p role="alert">'+(t?"সকলো প্ৰশ্ন লোড কৰিব পৰা নগ’ল।":"Some questions could not be loaded.")+'</p><button type="button" class="btn btn-primary" data-retry-questions>'+(t?"পুনৰ চেষ্টা কৰক":"Try again")+"</button></div></section>",e.querySelector("[data-retry-questions]").onclick=()=>location.reload()}async function Ha(e,t){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`;try{const s=await API.getTopic(t.cat.id,t.topic.id,t.sub&&t.sub.id,t.cat&&t.cat.contentLayout);s&&(t.topic=Object.assign({},t.topic,s),t.topic.title=t.topic.title||t.title,t.nQuestions=(s.questions||[]).length)}catch{return ut(e)}if(t.cat.id==="study-guides")return ja(e,t);const a=t.topic.questions||[];e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">${Da(t)}</nav>
        <h1>${c(x(t.topic.title))}</h1>
        <p class="page-desc">${c(x(t.topic.description))||""}</p>
      </div>

      <div class="topic-layout" style="max-width:100%; margin:0 auto;">
        <div>
          <div class="qa-toolbar" style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:10px; margin-bottom:16px;">
            <span class="qt-info" style="font-weight:700; font-size:0.92rem; color:var(--ink-soft,#64748b);">${a.length} ${d("topic.questions")}</span>
            <div class="qa-actions" style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
              <button class="btn btn-sm btn-outline qa-tool-btn" id="qa-reading" type="button" style="display:inline-flex; align-items:center; gap:6px; font-weight:700;">
                <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/></svg>
                Reading Mode
              </button>
              <div class="lang-switch" role="group" aria-label="Reading language" style="display:inline-flex; border-radius:10px; overflow:hidden; border:1px solid var(--border,#cbd5e1);">
                <button class="lang-btn ${u.lang==="as"?"active":""}" type="button" data-lang="as" style="padding:6px 12px; font-weight:700; border:none; cursor:pointer;">${d("topic.lang.as")}</button>
                <button class="lang-btn ${u.lang==="en"?"active":""}" type="button" data-lang="en" style="padding:6px 12px; font-weight:700; border:none; cursor:pointer;">${d("topic.lang.en")}</button>
              </div>
            </div>
          </div>
          <div id="qa-list" class="qa-list" style="width:100%; box-sizing:border-box;"></div>
        </div>
      </div>
    `,Rn(),ve(O(t.cat.id)),b("#qa-reading").addEventListener("click",Hn),M(".lang-btn").forEach(s=>{s.addEventListener("click",()=>{u.lang=s.dataset.lang,document.body.setAttribute("data-lang",u.lang),M(".lang-btn").forEach(n=>n.classList.toggle("active",n.dataset.lang===u.lang)),jn()})})}function ja(e,t){const a=t.topic.questions||t.topic.sections||[],s=u.lang==="as",o=t.cat&&t.cat.id==="articles"?s?"প্ৰবন্ধ পঢ়া • পঢ়া-মাত্ৰ":"Read Articles • Reading Only":s?"সম্পূৰ্ণ অধ্যয়ন নিৰ্দেশিকা (Theory Guide)":"Complete In-Depth Study Guide";e.innerHTML=`
      <div class="page-head" style="text-align:left; max-width:860px; margin:0 auto 20px auto; padding:0 16px; box-sizing:border-box;">
        <nav class="breadcrumb">${Da(t)}</nav>
        <h1 class="art-main-title">${c(x(t.topic.title))}</h1>
        <p class="page-desc" style="font-size:0.96rem; line-height:1.6; color:var(--ink-soft,#475569); margin:0 0 16px 0;">${c(x(t.topic.description))||""}</p>
        
        <div class="art-top-bar">
          <span style="font-size:0.82rem; font-weight:800; color:var(--primary,#2563eb); text-transform:uppercase; letter-spacing:0.5px; display:inline-flex; align-items:center; gap:6px;">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/></svg>
            ${o}
          </span>
          <div class="art-lang-switch-box" role="group" aria-label="Article Language">
            <button class="art-glang-btn ${u.lang==="as"?"active":""}" type="button" data-lang="as">
              <span class="active-dot"></span>অসমীয়া
            </button>
            <button class="art-glang-btn ${u.lang==="en"?"active":""}" type="button" data-lang="en">
              <span class="active-dot"></span>English
            </button>
          </div>
        </div>
      </div>

      <div class="article-wrapper" style="max-width:860px; margin:0 auto; padding:0 16px 50px 16px; box-sizing:border-box;">
        <article id="article-body-content" class="article-card-box"></article>
      </div>

      <style>
        .art-main-title { font-size: 1.8rem; font-weight: 900; line-height: 1.35; color: var(--ink, #0f172a); margin-bottom: 10px; letter-spacing: -0.3px; }
        .art-top-bar { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; border-top: 1px solid var(--border, #e2e8f0); border-bottom: 1px solid var(--border, #e2e8f0); padding: 12px 0; }
        .art-lang-switch-box { display: inline-flex; background: var(--bg-subtle, #f1f5f9); border: 1.5px solid var(--border, #cbd5e1); border-radius: 24px; padding: 3px; gap: 2px; }
        .art-glang-btn { display: inline-flex; align-items: center; gap: 5px; padding: 6px 14px; font-weight: 700; font-size: 0.82rem; border-radius: 20px; border: none; cursor: pointer; transition: all 0.2s ease-in-out; background: transparent; color: var(--ink-soft, #64748b); }
        .art-glang-btn .active-dot { width: 6px; height: 6px; border-radius: 50%; background: #22c55e; display: none; }
        .art-glang-btn.active { background: #2563eb !important; color: #ffffff !important; box-shadow: 0 2px 8px rgba(37, 99, 235, 0.35); }
        .art-glang-btn.active .active-dot { display: inline-block; }
        .article-card-box { background: var(--card-bg, #ffffff); border: 1px solid var(--border, #e2e8f0); border-radius: 20px; padding: 36px 32px; box-shadow: 0 10px 30px -6px rgba(15,23,42,0.04); text-align: left; }
        .article-part-block { margin-bottom: 34px; padding-bottom: 26px; border-bottom: 1px dashed var(--border, #e2e8f0); }
        .article-part-block:last-child { border-bottom: none; margin-bottom: 0; padding-bottom: 0; }
        .art-headline { font-size: 1.3rem; font-weight: 800; color: var(--ink, #0f172a); margin: 0 0 14px 0; line-height: 1.4; display: flex; align-items: flex-start; gap: 8px; }
        .art-paragraph { font-size: 1.02rem; line-height: 1.85; color: var(--ink-soft, #334155); margin: 0 0 16px 0; text-align: left; word-break: break-word; font-weight: 400; }
        .art-keynote { background: var(--bg-subtle, #f8fafc); border-left: 4px solid var(--primary, #2563eb); padding: 14px 18px; border-radius: 10px; font-size: 0.92rem; line-height: 1.65; color: var(--ink-muted, #475569); border-top: 1px solid var(--border, #f1f5f9); border-right: 1px solid var(--border, #f1f5f9); border-bottom: 1px solid var(--border, #f1f5f9); }
        
        @media (max-width: 640px) {
          .art-main-title { font-size: 1.35rem !important; line-height: 1.35 !important; }
          .article-card-box { padding: 20px 16px !important; border-radius: 14px !important; }
          .art-headline { font-size: 1.12rem !important; }
          .art-paragraph { font-size: 0.95rem !important; line-height: 1.75 !important; }
          .art-top-bar { justify-content: center !important; flex-direction: column !important; text-align: center !important; gap: 10px !important; }
          .art-lang-switch-box { width: 100% !important; justify-content: center !important; }
          .art-glang-btn { flex: 1 !important; justify-content: center !important; padding: 8px 0 !important; }
        }

        [data-theme="dark"] .article-card-box { background: var(--bg-soft, #0f172a) !important; border-color: var(--border, #2b3a55) !important; }
        [data-theme="dark"] .art-lang-switch-box { background: #0f172a !important; border-color: #334155 !important; }
        [data-theme="dark"] .art-glang-btn { color: #94a3b8 !important; }
        [data-theme="dark"] .art-keynote { background: #1e293b !important; border-color: #334155 !important; color: #cbd5e1 !important; }
      </style>
    `,(()=>{const l=b("#article-body-content");l&&(l.innerHTML=["en","as"].map(r=>{const p=r==="as"?"গুৰুত্বপূৰ্ণ বিষয় (Key Takeaway)":"Key Highlights";return`<div data-axo-lang="${r}">${a.map(h=>{const m=B(h,"question",r),f=B(h,"answer",r),v=B(h,"explanation",r);return`
            <div class="article-part-block">
              <h2 class="art-headline">
                <span>${L(m)}</span>
              </h2>
              <div class="art-paragraph">${L(f)}</div>
              ${v?`
                <div class="art-keynote">
                  <b style="color:var(--primary,#2563eb);">${p}:</b> ${L(v)}
                </div>`:""}
            </div>
          `}).join("")}</div>`}).join(""),fe(l))})(),ve(O(t.cat&&t.cat.id)),M(".art-glang-btn").forEach(l=>{l.addEventListener("click",()=>{const r=l.dataset.lang;u.lang!==r&&(u.lang=r,document.body.setAttribute("data-lang",u.lang),M(".art-glang-btn").forEach(p=>{p.classList.toggle("active",p.dataset.lang===u.lang)}))})})}function Rn(){const e=Ot();if(!e)return;const t=e.topic.questions||[],a=0,s=t,n=b("#qa-list"),o=/(?:^|\/)(image-series|image-analogy)$/.test(e.path||"");n.classList.toggle("nv-fig-wide",o),s.length?(n.innerHTML=s.map((i,l)=>{const r=a+l+1,p=u.mock&&u.mock.testLang?u.mock.testLang:u.lang,h=p==="as"?"en":"as";return`<div data-axo-lang="${p}">${Bt(i,r,p)}</div><div data-axo-lang="${h}">${Bt(i,r,h)}</div>`}).join(""),fe(n)):n.innerHTML=`<div class="qa-empty"><div class="big">
        <svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/></svg>
      </div><p>${d("toast.noquestions")}</p></div>`}function Bt(e,t,a){{const s=B(e,"question",a),n=B(e,"answer",a),o=K(e,a),i=B(e,"explanation",a),l=Te(e),r=Le(e),p=a,h=e.a&&typeof e.a=="object"&&e.a[p]||e.a||e.answer;return Array.isArray(h)||n.includes("qa-step-line")?`
            <article class="qa-card" data-n="${t}" style="box-sizing:border-box; width:100%; background:var(--card-bg,#fff); border:1px solid var(--border,#e2e8f0); border-radius:12px; padding:18px 20px; margin-bottom:16px; box-shadow:0 2px 6px rgba(0,0,0,0.03); text-align:left;">
              <div class="qa-q" style="margin:0 0 10px 0; padding:0; font-size:1rem; font-weight:700; color:var(--ink,#0f172a); line-height:1.5; text-align:left;">
                ${t}. ${L(s)}
              </div>
              ${l}
              ${r?$e(e,{compact:!0}):o.length?`
                <div class="qa-options-inline" style="margin:0 0 12px 0; padding:0; font-size:0.92rem; color:var(--ink-soft,#334155); display:flex; flex-direction:column; gap:6px; font-weight:500; text-align:left; align-items:flex-start;">
                  ${o.map((f,v)=>{const g=`(${String.fromCharCode(65+v)}) ${f}`;return`<span>${L(g)}</span>`}).join("")}
                </div>`:""}
              <div class="qa-solution" style="border-top:1px dashed var(--border,#e2e8f0); padding-top:10px; margin:0; font-size:0.9rem; line-height:1.6; color:var(--ink-soft,#334155); text-align:left;">
                <div class="a-body" style="margin:0; padding:0; text-align:left;">${n}</div>
                ${i?`
                  <div class="qa-exp" style="margin-top:8px; padding:0; font-size:0.86rem; color:var(--ink-muted,#64748b); text-align:left;">
                    <b style="color:var(--ink,#0f172a);">${a==="as"?"ব্যাখ্যা":"Explanation"}:</b> ${i}
                  </div>`:""}
              </div>
            </article>`:`
            <article class="qa-card" data-n="${t}" style="box-sizing:border-box; width:100%; background:var(--card-bg,#fff); border:1px solid var(--border,#e2e8f0); border-radius:14px; padding:18px 20px; margin-bottom:16px; box-shadow:0 2px 6px rgba(0,0,0,0.03); text-align:left;">
              <div class="qa-q" style="display:flex; align-items:flex-start; gap:10px; margin:0 0 12px 0; padding:0; text-align:left;">
                <span class="qno" style="flex-shrink:0; width:28px; height:28px; border-radius:8px; background:var(--primary-soft,#eff6ff); color:var(--primary,#2563eb); font-weight:800; font-size:0.88rem; display:inline-flex; align-items:center; justify-content:center; line-height:1; box-sizing:border-box; margin-top:1px;">${t}</span>
                <span class="qtext" style="flex:1; font-weight:500; font-size:0.96rem; color:var(--ink,#0f172a); line-height:1.55; text-align:left; margin:0; padding:0;">${L(s)}</span>
              </div>
              ${l}
              ${r?$e(e):o.length?`
                <div class="qa-options" style="display:flex; flex-direction:column; gap:8px; margin:0 0 12px 0; padding:0; text-align:left;">
                  ${o.map((f,v)=>`
                    <div style="font-size:0.88rem; color:var(--ink-soft,#334155); background:var(--bg-subtle,#f8fafc); padding:8px 12px; border-radius:8px; border:1px solid var(--border,#e2e8f0); display:flex; align-items:flex-start; gap:6px; text-align:left;">
                      <b style="color:var(--primary,#2563eb); flex-shrink:0;">(${String.fromCharCode(65+v)})</b>
                      <span style="flex:1; line-height:1.4;">${L(f)}</span>
                    </div>
                  `).join("")}
                </div>`:""}
              <div class="qa-a" style="margin:10px 0 0 0; padding:0; display:flex; align-items:flex-start; gap:6px; text-align:left;">
                <span class="a-label" style="font-weight:700; color:var(--primary,#2563eb); flex-shrink:0; font-size:0.92rem;">${d("topic.answer")}:</span>
                <span class="a-body" style="font-weight:600; color:var(--ink,#0f172a); line-height:1.45; font-size:0.92rem; text-align:left;">${L(n)}</span>
              </div>
              ${i?`
                <div class="qa-exp" style="margin-top:8px; padding:0; font-size:0.86rem; color:var(--ink-muted,#64748b); line-height:1.45; text-align:left;">
                  <b style="color:var(--ink,#0f172a);">${a==="as"?"ব্যাখ্যা":"Explanation"}:</b> ${L(i)}
                </div>`:""}
            </article>`}}function Dn(){let e=b("#read-modal");return e||(e=document.createElement("div"),e.id="read-modal",e.className="read-full",e.hidden=!0,e.setAttribute("role","dialog"),e.setAttribute("aria-modal","true"),e.setAttribute("aria-labelledby","read-doc-title"),e.innerHTML=`
      <div class="read-progress" id="read-progress" aria-hidden="true"><span></span></div>
      <div class="read-full-scroll" id="read-modal-body" tabindex="-1"></div>
      <button id="read-modal-close" class="read-close read-full-exit" type="button" aria-label="${c(d("topic.readingClose"))}" title="${c(d("topic.readingClose"))}">
        <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
      </button>`,document.body.appendChild(e),b("#read-modal-close",e).addEventListener("click",Ft),e.querySelector(".read-full-scroll").addEventListener("scroll",zt,{passive:!0}),document.addEventListener("keydown",t=>{t.key==="Escape"&&!e.hidden&&Ft()}),e)}function zt(){const e=b("#read-modal");if(!e||e.hidden)return;const t=e.querySelector(".read-full-scroll"),a=b("#read-progress",e)&&b("#read-progress",e).firstElementChild;if(!t||!a)return;const s=t.scrollHeight-t.clientHeight;a.style.width=(s>0?Math.min(100,Math.max(0,t.scrollTop/s*100)):0).toFixed(2)+"%"}function Hn(){if(!Ot())return;const t=Dn();Ba(),t.hidden=!1,t.querySelector(".read-full-scroll").scrollTop=0,document.body.classList.add("reading-open"),zt();const a=t.querySelector(".read-full-scroll");a&&a.focus({preventScroll:!0})}function Ft(){const e=b("#read-modal");if(!e||e.hidden)return;e.hidden=!0,document.body.classList.remove("reading-open");const t=b("#qa-reading");t&&t.focus({preventScroll:!0})}function Ba(){const e=Ot(),t=b("#read-modal");if(!e||!t)return;const a=b("#read-modal-body",t);if(!a)return;const s=e.topic.questions||[],n=u.mock&&u.mock.testLang?u.mock.testLang:u.lang,o=/(?:^|\/)(image-series|image-analogy)$/.test(e.path||"");a.innerHTML=`
      <div class="container">
        <div class="page-head">
          <h1 id="read-doc-title">${c(x(e.topic.title))}</h1>
          <p class="page-desc">${c(x(e.topic.description))||""}</p>
        </div>
        <div class="qa-list${o?" nv-fig-wide":""}">
          ${s.map((i,l)=>Bt(i,l+1,n)).join("")}
        </div>
      </div>`,fe(a)}function jn(){const e=b("#read-modal");if(!e||e.hidden)return;const t=e.querySelector(".read-full-scroll").scrollTop;Ba(),e.querySelector(".read-full-scroll").scrollTop=t,zt()}function Ot(){const e=Ce();return e[0]!=="topic"?null:u.topicMap[e.slice(1).join("/")]}function Bn(e){const t=Ra(u.topicIndex);e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb"><a href="/">${d("breadcrumb.home")}</a><span class="bc-sep">/</span><span>${d("page.trending.title")}</span></nav>
        <h1>${d("page.trending.title")}</h1>
        <p class="page-desc">${d("page.trending.sub")}</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        <div class="simple-list">
          ${t.map((a,s)=>`
            <a class="topic-card reveal" href="/topic/${a.path}" style="--cat:${O(a.cat.id)}" data-delay="${s%10*40}">
              <span class="topic-ico">${Ae(a.topic.id,a.cat.id)}</span>
              <span class="rank">${s+1}</span>
              <span style="display:flex; flex-direction:column; gap:2px;">
                <span style="font-weight:600; font-size:0.91rem; color:var(--ink,#0f172a);">${c(x(a.title))}</span>
                <span id="trend-count-${a.path.replace(/\//g,"-")}">${c(x(a.cat.name))}${a.sub?" • "+c(x(a.sub.name)):""} • ${a.cat.id==="study-guides"?u.uiLang==="as"?"পঢ়ক →":"Read Guide →":`${a.nQuestions||0} ${d("topic.questions")}`}</span>
              </span>
            </a>`).join("")}
        </div>
      </section>`,H()}async function zn(e,t){const a=u.lang==="as";let s="",n="",o="";if(t==="about")s=a?"axomexam সম্পৰ্কে":"About axomexam",n=a?"আমি কোন, আমাৰ অধ্যয়ন সামগ্ৰী কেনেদৰে প্ৰস্তুত কৰা হয়, আৰু অসমৰ প্ৰতিজন পৰীক্ষাৰ্থীৰ বাবে ইয়াক কেনেদৰে বিনামূলীয়া আৰু নিৰ্ভুল ৰখা হয়।":"Who we are, how our study material is prepared, and how we keep it free and accurate for every Assam exam aspirant.",o=a?`
        <p><strong>axomexam.in</strong> হৈছে অসমৰ চৰকাৰী নিযুক্তি পৰীক্ষা আৰু ৰাজ্যখনত জনপ্ৰিয় কেন্দ্ৰীয় পৰীক্ষাসমূহৰ বাবে প্ৰস্তুতি চলাই থকা প্ৰাৰ্থীসকলৰ বাবে এখন স্বতন্ত্ৰ, বিনামূলীয়া অধ্যয়ন মঞ্চ। ই দ্বিভাষিক অনুশীলন প্ৰশ্নৰ এখন সৰু সংগ্ৰহ হিচাপে আৰম্ভ হৈছিল আৰু এতিয়া সাধাৰণ জ্ঞান, গণিত, সাধাৰণ বিজ্ঞান, যুক্তি, সাধাৰণ ইংৰাজী আৰু কম্পিউটাৰ সজাগতা সামৰি এটা সংগঠিত লাইব্ৰেৰী হৈ পৰিছে — য'ত প্ৰতিটো প্ৰশ্ন, উত্তৰ আৰু ব্যাখ্যা ইংৰাজী আৰু অসমীয়া দুয়োটা ভাষাত উপলব্ধ।</p>

        <h2>আমাৰ লক্ষ্য</h2>
        <p>আমাৰ বিশ্বাস যে সৰু চহৰত পঢ়া এজন প্ৰাৰ্থীয়ে চহৰৰ কোচিং কেন্দ্ৰৰ প্ৰাৰ্থীৰ দৰেই একে মানৰ অনুশীলন সমল পোৱা উচিত — কোনো মাচুল নিদিয়াকৈ আৰু একাউণ্ট নখুলাকৈ। axomexam.in ৰ প্ৰতিটো অংশ পঢ়া, অনুশীলন কৰা আৰু ডাউনল'ড কৰা বিনামূলীয়া, আৰু ভাষা কেতিয়াও প্ৰস্তুতিৰ বাধা নহয়।</p>

        <h2>আমি কি আগবঢ়াওঁ</h2>
        <ul>
          <li><strong>বিষয়ভিত্তিক প্ৰশ্ন-সংগ্ৰহ:</strong> সাধাৰণ জ্ঞান, গণিত, সাধাৰণ বিজ্ঞান, যুক্তি আৰু ইংৰাজীত, প্ৰতিটোৰ উত্তৰ আৰু প্ৰয়োজনত ধাপে ধাপে সমাধানসহ।</li>
          <li><strong>সময় নিৰ্ধাৰিত মক টেষ্ট:</strong> প্ৰকৃত প্ৰশ্নকাকতৰ আৰ্হি অনুসৰি, লাইভ কাউণ্টডাউন, তৎক্ষণাত ফলাফল আৰু উত্তৰ পুনৰীক্ষণসহ।</li>
          <li><strong>বিগত বৰ্ষৰ সমাধান কৰা প্ৰশ্নকাকত:</strong> SSC, ৰে'লৱে, অসম আৰক্ষী, গুৱাহাটী উচ্চ ন্যায়ালয়, DHS আৰু DME আদি পৰীক্ষাৰ বাবে।</li>
          <li><strong>ই-বুক আৰু PDF নোট:</strong> পুনৰাবৃত্তিৰ বাবে, অসমৰ ইতিহাস, ভাৰতীয় ৰাজনীতি, ভূগোল, অৰ্থনীতি, কলা আৰু সংস্কৃতি আদি সামৰি।</li>
          <li><strong>এখন বিনামূলীয়া Android এপ:</strong> যাতে অনুশীলন সামগ্ৰী য'ত-ত'ৱে অফলাইনত ব্যৱহাৰ কৰিব পাৰি।</li>
        </ul>

        <h2>আমাৰ সমল কেনেদৰে প্ৰস্তুত কৰা হয়</h2>
        <p>প্ৰতিটো বিষয় প্ৰথমে সংশ্লিষ্ট পৰীক্ষাৰ চৰকাৰী পাঠ্যক্ৰম অনুসৰি শিতান আৰু বিষয়ত ভাগ কৰা হয়। তাৰ পিছত বিষয় অনুসৰি প্ৰশ্ন যোগ কৰি সত্যতা, বানান আৰু স্পষ্টতা পৰীক্ষা কৰা হয়। যি প্ৰাৰ্থীয়ে এটা প্ৰশ্ন ভুল কৰিছে তেওঁ উত্তৰটো মুখস্থ নকৰি ধাৰণাটো বুজি পোৱাৰ বাবে সহজ ভাষাত ব্যাখ্যা লিখা হয়। প্ৰকাশৰ আগতে তথ্যসমূহ চৰকাৰী জাননী, মানক প্ৰসংগ পুথি আৰু ৰাজহুৱাভাৱে উপলব্ধ চৰকাৰী উৎসৰ সৈতে মিলাই পৰীক্ষা কৰা হয়।</p>

        <h2>সম্পাদকীয় মান</h2>
        <p>সকলো সামগ্ৰী axomexam সম্পাদকীয় দলৰ দ্বাৰা প্ৰস্তুত আৰু পৰ্যালোচনা কৰা হয়, যিয়ে কেৱল এই মঞ্চৰ অধ্যয়ন সমলত কাম কৰে। কোনো পৰীক্ষা, কোচিং প্ৰতিষ্ঠান বা সামগ্ৰী অন্তৰ্ভুক্ত কৰাৰ বাবে আমি ধন লোৱা নাই, আৰু পৃষ্ঠপোষকতা কৰা সামগ্ৰী কেতিয়াও অধ্যয়ন সমল হিচাপে প্ৰকাশ নকৰা হয়। পাঠ্যক্ৰম, পৰীক্ষাৰ আৰ্হি বা তথ্য সলনি হ'লে পৃষ্ঠাসমূহ নিয়মীয়াকৈ পৰ্যালোচনা আৰু হালনাগাদ কৰা হয়।</p>

        <h2>শুদ্ধতা আৰু সংশোধন</h2>
        <p>আমি প্ৰতিটো তথ্য সঠিক ৰাখিবলৈ চেষ্টা কৰোঁ, কিন্তু পৰীক্ষাৰ আৰ্হি, পাঠ্যক্ৰমৰ বিৱৰণ আৰু চৰকাৰী জাননী সলনি হ'ব পাৰে। axomexam.in এখন স্বতন্ত্ৰ অধ্যয়ন সহায়িকা, চৰকাৰী প'ৰ্টেল নহয় — তাৰিখ, যোগ্যতা আৰু পৰীক্ষাৰ আৰ্হি সদায় চৰকাৰী জাননীৰ পৰা নিশ্চিত কৰক। আপুনি কিবা ভুল বা ভাঙা লিংক পালে পৃষ্ঠাৰ লিংক আৰু সঠিক তথ্যসহ আমালৈ লিখক, আমি যাচাই কৰি সংশোধন কৰিম। সংশোধন আৰু অৱদান কেতিয়াও কোনো বাণিজ্যিক উদ্দেশ্যত ব্যৱহাৰ কৰা নহয়।</p>

        <h2>axomexam কাৰ দ্বাৰা পৰিচালিত</h2>
        <p>axomexam.in প্ৰতিষ্ঠা আৰু সম্পাদনা কৰে <strong>axomexam সম্পাদকীয় দলে</strong>। সম্পাদকীয় দলত আছে <strong>হৰ্ষ বৰ্মন</strong> (দল পৰিচালক, ইতিহাসত M.A.), <strong>অভিক ৰয়</strong> (দল সদস্য, MBA) আৰু <strong>গৌতম দাস</strong> (দল সদস্য, B.Sc.)। তেওঁলোকৰ ভূমিকা আৰু পৰ্যালোচনাৰ কাৰ্যপ্ৰবাহ <a href="/editorial-team/">সম্পাদকীয় দল পৃষ্ঠা</a>ত বৰ্ণনা কৰা হৈছে।</p>

        <h2>এই ছাইট কাৰ বাবে</h2>
        <p>এই সামগ্ৰী ADRE তৃতীয় আৰু চতুৰ্থ শ্ৰেণী, অসম আৰক্ষী উপ-পৰিদৰ্শক আৰু কনিষ্টবল, APSC, পঞ্চায়ত আৰু গ্ৰামোন্নয়ন, বন বিভাগ, DHS আৰু DME, লগতে SSC CGL, CHSL আৰু GD, আৰু RRB NTPC আৰু Group D ৰ দৰে কেন্দ্ৰীয় পৰীক্ষাৰ প্ৰাৰ্থীসকলৰ বাবে ডিজাইন কৰা হৈছে। আপুনি আৰম্ভণিৰ পৰা শিকিছে নে চূড়ান্ত পুনৰাবৃত্তি কৰিছে, বিষয়ভিত্তিক গাঁথনিয়ে আপোনাক নিজৰ গতিত অধ্যয়ন কৰিবলৈ দিয়ে।</p>

        <h2>যোগাযোগ কৰক</h2>
        <p>প্ৰশ্ন, সংশোধন আৰু পৰামৰ্শ সদায় স্বাগতম। <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a> লৈ ইমেইল কৰক বা আমাৰ <a href="/contact/">যোগাযোগ পৃষ্ঠা</a> ব্যৱহাৰ কৰক। আমি সাধাৰণতে দুৰৰ পৰা তিনি কৰ্মদিৱসৰ ভিতৰত উত্তৰ দিওঁ।</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>শেষ হালনাগাদ:</strong> 20 ছেপ্তেম্বৰ 2026 &middot; প্ৰকাশক: axomexam.in</p>
      `:`
        <p><strong>axomexam.in</strong> is an independent, free study platform for candidates preparing for government recruitment examinations in Assam and for central examinations that are popular in the state. It began as a small collection of bilingual practice questions and has grown into a structured library that covers General Knowledge, Mathematics, General Science, Reasoning Ability, General English and Computer Awareness — with every question, answer and explanation available in both English and Assamese.</p>

        <h2>Our Mission</h2>
        <p>We believe that a candidate studying in a small town should have access to the same quality of practice material as a candidate in a city coaching centre — without paying a fee and without creating an account. Every part of axomexam.in is free to read, practise and download, and language is never a barrier to preparation.</p>

        <h2>What We Offer</h2>
        <ul>
          <li><strong>Topic-wise question banks</strong> in General Knowledge, Mathematics, General Science, Reasoning and English, each with answers and, wherever needed, step-by-step working.</li>
          <li><strong>Timed mock tests</strong> that follow the real paper pattern, with a live countdown, instant results and answer review.</li>
          <li><strong>Previous year solved papers</strong> for exams such as SSC, Railway, Assam Police, Guwahati High Court, DHS and DME.</li>
          <li><strong>E-books and PDF notes</strong> for revision, covering Assam History, Indian Polity, Geography, Economy, Art and Culture, and more.</li>
          <li><strong>A free Android app</strong> so practice material can be used offline on the go.</li>
        </ul>

        <h2>How Our Content Is Prepared</h2>
        <p>Each subject is first divided into sections and topics that follow the official syllabus of the relevant examination. Questions are then added topic by topic and checked for factual accuracy, spelling and clarity. Explanations are written in plain language so that a candidate who answered a question incorrectly can understand the concept instead of simply memorising the answer. Facts are cross-checked against official notifications, standard reference books and publicly available government sources before publishing.</p>

        <h2>Editorial Standards</h2>
        <p>All material is prepared and reviewed by the axomexam editorial team, which works only on study content for this platform. We do not accept payment for including any exam, coaching institute or product, and sponsored material is never published as study content. Pages are reviewed periodically and updated whenever a syllabus, exam pattern or fact changes.</p>

        <h2>Accuracy and Corrections</h2>
        <p>We try to keep every fact correct, but examination patterns, syllabus details and official notifications can change. axomexam.in is an independent study aid and not a government portal — always confirm dates, eligibility and exam patterns from the official notification. If you find an error or a broken link, write to us with the page link and the correct information, and we will verify it and make the correction. Corrections and contributions are never used for any commercial purpose.</p>

        <h2>Who This Site Is For</h2>
        <p>The material is designed for aspirants of ADRE Grade III and IV, Assam Police Sub-Inspector and Constable, APSC, Panchayat and Rural Development, Forest Department, DHS and DME, and for central exams such as SSC CGL, CHSL and GD, and RRB NTPC and Group D. Whether you are starting from the basics or doing a final revision, the topic-wise structure lets you study at your own pace.</p>

        <h2>Contact Us</h2>
        <p>Questions, corrections and suggestions are always welcome. Email <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a> or use our <a href="/contact/">contact page</a>. We usually reply within two to three working days.</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>Last updated:</strong> 20 September 2026 &middot; Publisher: axomexam.in</p>
      `;else if(t==="privacy"||t==="privacy-policy")s=a?"গোপনীয়তা নীতি":"Privacy Policy",n=a?"axomexam.in এ আপোনাৰ তথ্য কেনেকৈ সংগ্ৰহ, ব্যৱহাৰ আৰু সুৰক্ষিত কৰা হয়, কুকিজ, Google AdSense বিজ্ঞাপন আৰু আপোনাৰ অধিকাৰসমূহ।":"How axomexam.in collects, uses and protects information, how cookies and Google AdSense advertising work, and the choices and rights you have.",o=a?`
        <p>এই গোপনীয়তা নীতিয়ে ব্যাখ্যা কৰে যে আপুনি <strong>axomexam.in</strong> পৰিদৰ্শন বা ব্যৱহাৰ কৰোঁতে — আমাৰ ৱেবছাইট, অধ্যয়ন সামগ্ৰী, মক টেষ্ট, ই-বুক, ডাউনল'ডযোগ্য PDF টোকা আৰু আমাৰ Android এপ ব্যৱহাৰ কৰোঁতে — আমি কেনেকৈ তথ্য সংগ্ৰহ, ব্যৱহাৰ, সংৰক্ষণ আৰু ভাগ-বাটোৱাৰা কৰোঁ। ই আপোনাৰ ওচৰত থকা বিকল্পসমূহো ব্যাখ্যা কৰে।</p>
        <p>axomexam.in ব্যৱহাৰ কৰিলে আপুনি এই গোপনীয়তা নীতিত সন্মতি জনোৱা বুলি ধৰা হয়। কোনো অংশত সন্মত নহ'লে অনুগ্ৰহ কৰি ৱেবছাইট ব্যৱহাৰ নকৰিব।</p>

        <h3>1. আমি সংগ্ৰহ কৰা তথ্য</h3>
        <p><strong>1.1 আপুনি আমাক দিয়া তথ্য।</strong> প্ৰায় সকলো অধ্যয়ন সামগ্ৰী একাউণ্ট নাখুলাকৈ পঢ়িব, অনুশীলন কৰিব আৰু ডাউনল'ড কৰিব পাৰি। সমল পাবলৈ আমি নাম, ঠিকনা, জন্ম তাৰিখ বা পেমেন্ট তথ্য নিবিচাৰোঁ। আপুনি স্বইচ্ছাৰে দিয়া তথ্যহে সংগ্ৰহ কৰা হয় — যোগাযোগ ফৰ্ম বা ইমেইলত নাম, ইমেইল আৰু বাৰ্তা; প্ৰশ্ন আগবঢ়োৱা ফৰ্মত দিয়া নাম, ইমেইল আৰু প্ৰশ্ন; আৰু কপিৰাইট বা টেকডাউন অনুৰোধৰ সপক্ষে দিয়া তথ্য।</p>
        <p><strong>1.2 স্বয়ংক্ৰিয়ভাৱে সংগ্ৰহ কৰা তথ্য।</strong> বেছিভাগ ৱেবছাইটৰ দৰেই আমি আৰু আমাৰ তৃতীয় পক্ষৰ সেৱা প্ৰদানকাৰীয়ে কিছু কাৰিকৰী তথ্য স্বয়ংক্ৰিয়ভাৱে লিপিবদ্ধ কৰোঁ — IP ঠিকনা, ব্ৰাউজাৰৰ প্ৰকাৰ আৰু সংস্কৰণ, ডিভাইচ আৰু অপাৰেটিং চিষ্টেম, ভাষা, পৰিদৰ্শিত পৃষ্ঠা, পৰিদৰ্শনৰ তাৰিখ আৰু সময়, ব্যয় কৰা সময় আৰু প্ৰেৰণকাৰী লিংক। এই তথ্য সামগ্ৰিকভাৱে সুৰক্ষা, ত্ৰুটি-সমাধান, কাৰ্যক্ষমতা আৰু ব্যৱহাৰ বিশ্লেষণৰ বাবে ব্যৱহাৰ কৰা হয় আৰু ই আপোনাক পোনপটীয়াকৈ চিনাক্ত নকৰে।</p>
        <p><strong>1.3 আপোনাৰ ডিভাইচত সংৰক্ষিত পছন্দ।</strong> আপুনি বাছনি কৰা ভাষা (ইংৰাজী বা অসমীয়া) আৰু লাইট বা ডাৰ্ক থীম মনত ৰাখিবলৈ আমি ব্ৰাউজাৰৰ লোকেল ষ্ট'ৰেজ ব্যৱহাৰ কৰোঁ। এই সেটিংসমূহ আপোনাৰ ডিভাইচতে থাকে আৰু আপোনাক চিনাক্ত কৰিবলৈ ব্যৱহাৰ নহয়।</p>

        <h3>2. কুকিজ আৰু একেধৰণৰ প্ৰযুক্তি</h3>
        <p>কুকিজ হৈছে ৱেবছাইটে আপোনাৰ ডিভাইচত ৰখা সৰু টেক্সট ফাইল। আমি আৰু আমাৰ তৃতীয় পক্ষৰ অংশীদাৰসকলে তলত দিয়া উদ্দেশ্যত কুকি, ৱেব বিকন, পিক্সেল আৰু একেধৰণৰ প্ৰযুক্তি ব্যৱহাৰ কৰোঁ।</p>
        <ul>
          <li><strong>অত্যাৱশ্যকীয় / পছন্দ কুকি:</strong> ছাইট কাৰ্যক্ষম ৰাখিবলৈ আৰু আপোনাৰ থীম আৰু ভাষাৰ বাছনি মনত ৰাখিবলৈ।</li>
          <li><strong>এনালিটিক্স কুকি:</strong> দৰ্শকে ছাইট কেনেকৈ ব্যৱহাৰ কৰে বুজি সমল আৰু গতি উন্নত কৰিবলৈ।</li>
          <li><strong>বিজ্ঞাপন কুকি:</strong> Google আৰু অন্য বিজ্ঞাপন অংশীদাৰসকলে বিজ্ঞাপন দেখুৱাব আৰু জোখ ল'বলৈ, লগতে ব্যক্তিগতকৃত বিজ্ঞাপনৰ বাবেও।</li>
        </ul>
        <p>ব্ৰাউজাৰৰ সেটিঙৰ জৰিয়তে আপুনি কুকি নিয়ন্ত্ৰণ বা মচিব পাৰে। কুকি অক্ষম কৰিলে ৱেবছাইটৰ কিছুমান অংশ (যেনে থীম আৰু ভাষাৰ স্মৃতি) ইচ্ছামতে কাম নকৰিব পাৰে।</p>
        <p><button type="button" class="btn btn-primary" data-axo-consent-open>কুকি পছন্দ সলনি কৰক</button></p>

        <h3>3. Google AdSense আৰু তৃতীয় পক্ষৰ বিজ্ঞাপন</h3>
        <p>অধ্যয়ন সামগ্ৰী বিনামূলীয়া ৰাখিবলৈ axomexam.in বিজ্ঞাপনেৰে চলি থাকে। আমি <strong>Google AdSense</strong> ব্যৱহাৰ কৰোঁ আৰু অন্য তৃতীয় পক্ষৰ বিজ্ঞাপন নেটৱৰ্কৰ সৈতেও কাম কৰিব পাৰোঁ।</p>
        <ul>
          <li>তৃতীয় পক্ষৰ বিক্ৰেতা, <strong>Google সহ</strong>, এই ৱেবছাইট আৰু/বা ইণ্টাৰনেটৰ অন্য ৱেবছাইটলৈ আপোনাৰ আগৰ ভ্ৰমণৰ ভিত্তিত বিজ্ঞাপন দেখুৱাবলৈ কুকি ব্যৱহাৰ কৰে।</li>
          <li>Google এ বিজ্ঞাপন কুকি (যেনে <strong>DoubleClick DART কুকি</strong>) ব্যৱহাৰ কৰি আপোনালৈ প্ৰাসংগিক বিজ্ঞাপন দেখুৱাব পাৰে।</li>
          <li>আপোনাৰ অঞ্চল আৰু সন্মতিৰ ওপৰত নিৰ্ভৰ কৰি Google এ <strong>ব্যক্তিগতকৃত</strong> বা <strong>অ-ব্যক্তিগতকৃত</strong> বিজ্ঞাপন দেখুৱাব পাৰে। অ-ব্যক্তিগতকৃত বিজ্ঞাপন পৃষ্ঠাৰ সমলৰ ওপৰত আধাৰিত, আপোনাৰ আগৰ আচৰণৰ ওপৰত নহয়।</li>
          <li>তৃতীয় পক্ষৰ বিজ্ঞাপন নেটৱৰ্কে তেওঁলোকৰ নিজা কুকি বা একেধৰণৰ প্ৰযুক্তিৰ জৰিয়তে তথ্য সংগ্ৰহ কৰিব পাৰে, আৰু সেই তথ্যৰ ব্যৱহাৰ তেওঁলোকৰ নিজা গোপনীয়তা নীতিয়ে নিয়ন্ত্ৰণ কৰে।</li>
        </ul>
        <p><strong>ব্যক্তিগতকৃত বিজ্ঞাপনৰ পৰা আঁতৰি থকাৰ উপায়:</strong></p>
        <ul>
          <li>Google এ কৰা ব্যক্তিগতকৃত বিজ্ঞাপনৰ পৰা আঁতৰি থাকিবলৈ <a href="https://www.google.com/settings/ads" target="_blank" rel="noopener nofollow">Google Ads Settings</a> লৈ যাওক।</li>
          <li>কিছুমান তৃতীয় পক্ষৰ বিক্ৰেতাৰ কুকি ব্যৱহাৰৰ পৰা আঁতৰি থাকিবলৈ <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener nofollow">www.aboutads.info</a> লৈ যাওক।</li>
          <li>ইউৰোপীয় অৰ্থনৈতিক অঞ্চল, যুক্তৰাজ্য বা ছুইজাৰলেণ্ডত থাকিলে <a href="https://www.youronlinechoices.eu/" target="_blank" rel="noopener nofollow">www.youronlinechoices.eu</a> লৈ গৈ বিজ্ঞাপনৰ পছন্দ নিয়ন্ত্ৰণ কৰক।</li>
          <li>Google এ তেওঁৰ সেৱা ব্যৱহাৰ কৰা ছাইটৰ পৰা তথ্য কেনেকৈ ব্যৱহাৰ কৰে জানিবলৈ <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener nofollow">policies.google.com/technologies/ads</a> চাওক।</li>
        </ul>
        <p>ব্যক্তিগতকৃত বিজ্ঞাপনৰ পৰা আঁতৰি থকাৰ অৰ্থ এইটো নহয় যে আপুনি বিজ্ঞাপন নেদেখিব; ইয়াৰ অৰ্থ হ'ল আপুনি দেখা বিজ্ঞাপনবোৰ আপোনাৰ আগ্ৰহৰ সৈতে কম প্ৰাসংগিক হ'ব পাৰে।</p>
        <h3>ইইএ, যুক্তৰাজ্য আৰু ছুইজাৰলেণ্ডত সন্মতি</h3>
        <p>আপুনি ইউৰোপীয় অৰ্থনৈতিক অঞ্চল, যুক্তৰাজ্য বা ছুইজাৰলেণ্ডৰ পৰা আহিলে কোনো ব্যক্তিগতকৃত বিজ্ঞাপন বা বিজ্ঞাপন কুকি ব্যৱহাৰ কৰাৰ আগতে Google এ এখন সন্মতিৰ বাৰ্তা দেখুৱায়। এই সংলাপ axomexam.in এ নিজে নচলায় — ই Google ৰ প্ৰমাণিত সন্মতি পৰিচালনা মঞ্চ, AdSense ৰ <em>Privacy &amp; messaging</em> ৰ পৰা প্ৰকাশিত, আৰু ই আপোনাৰ উত্তৰ Transparency and Consent Framework (TCF v2.2) সন্মতি শৃংখল হিচাপে ৰাখে।</p>
        <ul>
        <li>আপুনি প্ৰতিটো উদ্দেশ্যৰ বাবে নিজে বাছনি কৰে। মানি লোৱাৰ লগতে অস্বীকাৰ কৰাৰ সুবিধাও একেখন স্ক্ৰীনতে থাকে, আৰু আপুনি উত্তৰ নিদিয়ালৈকে কেৱল অত্যাৱশ্যকীয় কুকিহে ৰখা হয়।</li>
        <li>আপোনাৰ বাছনি সলনি বা প্ৰত্যাহাৰ কৰিবলৈ ওপৰৰ <strong>কুকি পছন্দ সলনি কৰক</strong> বুটামটো ব্যৱহাৰ কৰক। ই সেই একেই Google বাৰ্তাখন পুনৰ খোলে, গতিকে সন্মতি দিয়াৰ দৰেই সহজে প্ৰত্যাহাৰ কৰিব পাৰি। Google এ নিজৰ বিজ্ঞাপনত দেখুওৱা গোপনীয়তা আৰু কুকি ছেটিংছ লিংকেও একেই কাম কৰে।</li>
        <li>আপোনাৰ তথ্য পাব পৰা বিজ্ঞাপন সহযোগীসকলৰ তালিকা সেই বাৰ্তাৰ ভিতৰতে দিয়া থাকে। Google আৰু সেই সহযোগীসকলে নিজৰ গোপনীয়তা নীতি অনুসৰি স্বতন্ত্ৰ তথ্য নিয়ন্ত্ৰক হিচাপে বিজ্ঞাপন পৰিচালনা কৰে।</li>
        <li>ইইএ বা যুক্তৰাজ্যৰ বাহিৰলৈ ব্যক্তিগত তথ্য স্থানান্তৰ কৰোঁতে Google এ নিজে প্ৰকাশ কৰা সুৰক্ষা ব্যৱস্থা — যেনে EU-US Data Privacy Framework আৰু standard contractual clauses — ৰ ওপৰত নিৰ্ভৰ কৰে।</li>
        <li>তথ্য সুৰক্ষা সম্পৰ্কীয় যিকোনো অনুৰোধ — প্ৰৱেশ, শুধৰণি, মচা, আপত্তি বা অভিযোগ — <a href="mailto:contact@axomexam.in">contact@axomexam.in</a> লৈ লিখক। আপোনাৰ ৰাষ্ট্ৰীয় তত্ত্বাৱধান কৰ্তৃপক্ষৰ ওচৰত অভিযোগ কৰাৰ অধিকাৰো আপোনাৰ আছে।</li>
        </ul>

        <h3>4. আমি তথ্য কেনেকৈ ব্যৱহাৰ কৰোঁ</h3>
        <ul>
          <li>ৱেবছাইট, সমল আৰু এপ পৰিচালনা, ৰক্ষণাবেক্ষণ আৰু উন্নত কৰিবলৈ।</li>
          <li>আপোনাৰ প্ৰশ্ন, সংশোধন, অৱদান আৰু টেকডাউন অনুৰোধৰ উত্তৰ দিবলৈ।</li>
          <li>মঞ্চখন বিনামূলীয়া ৰখা বিজ্ঞাপন দেখুৱাব আৰু জোখ ল'বলৈ।</li>
          <li>সুৰক্ষা ঘটনা, অপব্যৱহাৰ, স্পাম আৰু কাৰিকৰী ত্ৰুটি নিৰীক্ষণ কৰিবলৈ।</li>
          <li>কোন বিষয় আৰু সুবিধা আটাইতকৈ উপযোগী বুজি নতুন সমলৰ পৰিকল্পনা কৰিবলৈ।</li>
          <li>প্ৰযোজ্য আইনী দায়িত্ব পালন কৰিবলৈ।</li>
        </ul>

        <h3>5. তথ্য ভাগ-বাটোৱাৰা আৰু প্ৰকাশ</h3>
        <p>আমি আপোনাৰ ব্যক্তিগত তথ্য বিক্ৰী নকৰোঁ। কেৱল তলত দিয়া সীমিত অৱস্থাতহে তথ্য ভাগ কৰিব পাৰোঁ:</p>
        <ul>
          <li><strong>সেৱা প্ৰদানকাৰী আৰু বিজ্ঞাপন অংশীদাৰ:</strong> যেনে Google AdSense, হোষ্টিং, এনালিটিক্স আৰু ইমেইল প্ৰদানকাৰী, যিসকলে আমাৰ হৈ তথ্য প্ৰক্ৰিয়া কৰে।</li>
          <li><strong>আইনী প্ৰয়োজন:</strong> আইন, নিয়ম বা বলবৎ চৰকাৰী অনুৰোধ মানিবলৈ তথ্য প্ৰকাশ কৰিবলগীয়া হ'লে।</li>
          <li><strong>অধিকাৰ সুৰক্ষা:</strong> আমাৰ অধিকাৰ, ব্যৱহাৰকাৰী বা ৰাইজৰ সুৰক্ষা, বা জালিয়াতি আৰু সুৰক্ষা বিষয়ৰ তদন্তৰ বাবে প্ৰয়োজন হ'লে।</li>
          <li><strong>ব্যৱসায় হস্তান্তৰ:</strong> ৱেবছাইট বা ইয়াৰ সম্পদ হস্তান্তৰ বা একত্ৰীকৰণ হ'লে তথ্য সেই লেনদেনৰ অংশ হিচাপে হস্তান্তৰ হ'ব পাৰে।</li>
        </ul>

        <h3>6. তথ্য সংৰক্ষণ</h3>
        <p>যোগাযোগ আৰু অৱদানৰ বাৰ্তা কেৱল উত্তৰ দি সমাধান কৰিবলৈ যিমান প্ৰয়োজন তিমান সময় ৰাখোঁ, তাৰ পিছত ৰেকৰ্ড ৰাখিবলৈ এক যুক্তিসংগত সময়লৈ। স্বয়ংক্ৰিয়ভাৱে সংগ্ৰহ কৰা কাৰিকৰী আৰু এনালিটিক্স তথ্য এই নীতিত উল্লেখ কৰা উদ্দেশ্যৰ বাবে যিমান প্ৰয়োজন তিমান সময় সামগ্ৰিক ৰূপত সংৰক্ষণ কৰা হয়। বিজ্ঞাপন অংশীদাৰসকলে তেওঁলোকৰ নিজা নীতি অনুসৰি তথ্য সংৰক্ষণ কৰে।</p>

        <h3>7. তথ্য সুৰক্ষা</h3>
        <p>তথ্য সুৰক্ষিত ৰাখিবলৈ আমি যুক্তিসংগত কাৰিকৰী আৰু সাংগঠনিক ব্যৱস্থা লওঁ, য'ত ৱেবছাইট HTTPS ৰ জৰিয়তে পৰিৱেশন কৰাও অন্তৰ্ভুক্ত। তথাপিও ইণ্টাৰনেটত প্ৰেৰণ বা ইলেক্ট্ৰনিক সংৰক্ষণৰ কোনো পদ্ধতিয়েই সম্পূৰ্ণ নিৰাপদ নহয়, আৰু আমি সম্পূৰ্ণ নিৰাপত্তাৰ নিশ্চয়তা দিব নোৱাৰোঁ।</p>

        <h3>8. আপোনাৰ অধিকাৰ আৰু বিকল্প</h3>
        <p>আপোনাৰ অৱস্থানৰ ওপৰত নিৰ্ভৰ কৰি আপোনাৰ তলত দিয়া অধিকাৰ থাকিব পাৰে:</p>
        <ul>
          <li>আমাৰ ওচৰত থকা আপোনাৰ ব্যক্তিগত তথ্য চাবলৈ অনুৰোধ কৰা।</li>
          <li>আপোনাৰ ব্যক্তিগত তথ্য শুধৰোৱা বা মচিবলৈ অনুৰোধ কৰা।</li>
          <li>কিছুমান প্ৰক্ৰিয়াৰ বিৰোধিতা বা সীমাবদ্ধতা, আৰু সন্মতিভিত্তিক প্ৰক্ৰিয়াৰ সন্মতি প্ৰত্যাহাৰ।</li>
          <li>ব্যক্তিগতকৃত বিজ্ঞাপনৰ পৰা আঁতৰি থকা (ধাৰা 3 চাওক)।</li>
          <li>আপোনাৰ স্থানীয় তথ্য সুৰক্ষা কৰ্তৃপক্ষৰ ওচৰত অভিযোগ কৰা।</li>
        </ul>
        <p>এই অধিকাৰসমূহ ব্যৱহাৰ কৰিবলৈ <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a> লৈ ইমেইল কৰক। আমি যুক্তিসংগত সময়ৰ ভিতৰত উত্তৰ দিম আৰু আপোনাৰ অনুৰোধ যাচাই কৰিবলগীয়া হ'ব পাৰে।</p>

        <h3>9. শিশুৰ গোপনীয়তা</h3>
        <p>axomexam.in প্ৰতিযোগিতামূলক পৰীক্ষাৰ প্ৰাৰ্থীসকলৰ বাবে। আমি 13 বছৰৰ তলৰ (বা আপোনাৰ দেশত প্ৰযোজ্য ন্যূনতম বয়সৰ তলৰ) শিশুৰ পৰা সজ্ঞানে ব্যক্তিগত তথ্য সংগ্ৰহ নকৰোঁ। অভিভাৱকে এনে তথ্য দিয়া হৈছে বুলি ভাবিলে আমাক জনাওক, আমি মচি দিম।</p>

        <h3>10. তৃতীয় পক্ষৰ লিংক</h3>
        <p>কিছুমান পৃষ্ঠাই চৰকাৰী নিয়োগ প'ৰ্টেল, এপ ষ্ট'ৰ বা প্ৰসংগ উৎসৰ দৰে বাহ্যিক ৱেবছাইটলৈ লিংক দিয়ে। সেই ৱেবছাইটসমূহৰ গোপনীয়তা পদ্ধতি বা সমলৰ বাবে আমি দায়বদ্ধ নহয়, আৰু ব্যৱহাৰ কৰাৰ আগতে তেওঁলোকৰ গোপনীয়তা নীতি পঢ়িবলৈ পৰামৰ্শ দিওঁ।</p>

        <h3>11. আন্তৰ্জাতিক তথ্য স্থানান্তৰ</h3>
        <p>Google সহ আমাৰ সেৱা প্ৰদানকাৰীসকলে আপোনাৰ দেশৰ বাহিৰে অন্য দেশত তথ্য প্ৰক্ৰিয়া আৰু সংৰক্ষণ কৰিব পাৰে। প্ৰয়োজন হ'লে এনে স্থানান্তৰ তেওঁলোকৰ নিজা গোপনীয়তা নীতিত বৰ্ণনা কৰা উপযুক্ত সুৰক্ষাৰে কৰা হয়।</p>

        <h3>12. এই নীতিত পৰিৱৰ্তন</h3>
        <p>আমাৰ পদ্ধতি, প্ৰযুক্তি বা আইনী প্ৰয়োজনৰ পৰিৱৰ্তন প্ৰতিফলিত কৰিবলৈ আমি সময়ে সময়ে এই নীতি হালনাগাদ কৰিব পাৰোঁ। শেহতীয়া সংস্কৰণ সদায় এই পৃষ্ঠাত উপলব্ধ থাকিব আৰু তলৰ "শেষ হালনাগাদ" তাৰিখ সংশোধন কৰা হ'ব। পৰিৱৰ্তনৰ পিছত ৱেবছাইট ব্যৱহাৰ কৰি থাকিলে আপুনি হালনাগাদ নীতিত সন্মতি জনোৱা বুলি ধৰা হ'ব।</p>

        <h3>13. আমাৰ সৈতে যোগাযোগ</h3>
        <p>এই গোপনীয়তা নীতি বা আপোনাৰ তথ্যৰ বিষয়ে কোনো প্ৰশ্ন, চিন্তা বা অনুৰোধ থাকিলে যোগাযোগ কৰক:</p>
        <ul>
          <li><strong>ইমেইল:</strong> <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a></li>
          <li><strong>যোগাযোগ পৃষ্ঠা:</strong> <a href="/contact/">axomexam.in/contact</a></li>
        </ul>
        <p style="margin-top:20px; padding-top:14px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>শেষ হালনাগাদ:</strong> 20 ছেপ্তেম্বৰ 2026 &middot; প্ৰকাশক: axomexam.in</p>
      `:`
        <p>This Privacy Policy explains how <strong>axomexam.in</strong> ("we", "us", "our") collects, uses, stores and shares information when you visit or use our website, study material, mock tests, e-books, downloadable PDF notes and our Android app. It also describes the choices you have and how you can control the information connected with your use of the platform.</p>
        <p>By accessing or using axomexam.in you agree to this Privacy Policy. If you do not agree with any part of it, please do not use the website.</p>

        <h3>1. Information We Collect</h3>
        <p><strong>1.1 Information you give us.</strong> You can read, practise and download almost all study material without creating an account. We do not ask for your name, address, date of birth or payment details to access content. Personal information is collected only when you choose to provide it: your name, email address, subject and message through the contact form or email; any name, email and questions you submit through the Submit Q&amp;A form; and the details you provide to support a copyright or takedown request.</p>
        <p><strong>1.2 Information collected automatically.</strong> Like most websites, when you visit axomexam.in our servers and third-party service providers automatically record certain technical information, including IP address, browser type and version, device type and operating system, language, the pages you visit, the date and time of your visit, the time spent and the referring page or link. This information is used in aggregate for security, troubleshooting, performance and usage analysis and does not directly identify you.</p>
        <p><strong>1.3 Preferences stored on your device.</strong> We use your browser's local storage to remember choices such as your selected language (English or Assamese) and light or dark theme. These settings stay on your device and are not used to identify you.</p>

        <h3>2. Cookies and Similar Technologies</h3>
        <p>Cookies are small text files placed on your device by a website. We and our third-party partners use cookies, web beacons, pixels and similar technologies for the purposes described below.</p>
        <ul>
          <li><strong>Strictly necessary / preference cookies:</strong> to keep the site working and remember your theme and language choices.</li>
          <li><strong>Analytics cookies:</strong> to understand how visitors use the site so that we can improve content and speed.</li>
          <li><strong>Advertising cookies:</strong> set by Google and other advertising partners to display and measure advertisements, including personalised advertising.</li>
        </ul>
        <p>You can control or delete cookies through your browser settings. If you disable cookies, some parts of the website (for example theme and language memory) may not work as intended.</p>
        <p><button type="button" class="btn btn-primary" data-axo-consent-open>Change cookie preferences</button></p>

        <h3>3. Google AdSense and Third-Party Advertising</h3>
        <p>axomexam.in is supported by advertising so that the study material can remain free. We use <strong>Google AdSense</strong> and may also work with other third-party advertising networks and vendors.</p>
        <ul>
          <li>Third-party vendors, <strong>including Google</strong>, use cookies to serve ads based on your prior visits to this website and/or other websites on the internet.</li>
          <li>Google's use of advertising cookies (including the <strong>DoubleClick DART cookie</strong>) enables Google and its partners to serve ads to you based on your visit to our site and/or other sites on the internet.</li>
          <li>Depending on your region and consent choices, Google may serve either <strong>personalised</strong> or <strong>non-personalised</strong> ads. Non-personalised ads are based on the content of the page rather than your past behaviour.</li>
          <li>Third-party ad networks may collect information directly through their own cookies, web beacons or similar technologies, and their handling of that information is governed by their own privacy policies, not ours.</li>
        </ul>
        <p><strong>How to opt out of personalised advertising:</strong></p>
        <ul>
          <li>Visit <a href="https://www.google.com/settings/ads" target="_blank" rel="noopener nofollow">Google Ads Settings</a> to opt out of personalised advertising by Google.</li>
          <li>Visit <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener nofollow">www.aboutads.info</a> to opt out of some third-party vendors' use of cookies for personalised advertising.</li>
          <li>If you are in the European Economic Area, the United Kingdom or Switzerland, visit <a href="https://www.youronlinechoices.eu/" target="_blank" rel="noopener nofollow">www.youronlinechoices.eu</a> to manage your advertising preferences.</li>
          <li>Learn more about how Google uses information from sites that use its services at <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener nofollow">policies.google.com/technologies/ads</a>.</li>
        </ul>
        <p>Opting out of personalised advertising does not mean you will stop seeing ads; it means the ads you see may be less relevant to your interests.</p>
        <h3>Consent in the EEA, the UK and Switzerland</h3>
        <p>If you visit from the European Economic Area, the United Kingdom or Switzerland, Google shows a consent message before any personalised advertising or advertising cookie is used. axomexam.in does not run that dialog itself: it is Google's certified consent management platform, published from AdSense under <em>Privacy &amp; messaging</em>, and it stores your answer as a Transparency and Consent Framework (TCF v2.2) consent string.</p>
        <ul>
        <li>You choose purpose by purpose. Refusing is offered on the same screen as accepting, and only strictly necessary cookies are set until you answer.</li>
        <li>To change or withdraw your choice, use the <strong>Change cookie preferences</strong> button above. It re-opens that same Google message, so withdrawing consent is as easy as giving it. The privacy and cookie settings link that Google shows on its ads does the same.</li>
        <li>The advertising partners that may receive your data are listed inside that message. Google and those partners act as independent data controllers for the ads they serve, under their own privacy policies.</li>
        <li>Where personal data is transferred outside the EEA or the UK, Google relies on the safeguards it publishes, including the EU-US Data Privacy Framework and standard contractual clauses.</li>
        <li>For any data protection request — access, correction, erasure, objection or a complaint — write to <a href="mailto:contact@axomexam.in">contact@axomexam.in</a>. You also have the right to complain to your national supervisory authority.</li>
        </ul>

        <h3>4. How We Use Information</h3>
        <ul>
          <li>To operate, maintain and improve the website, content and app.</li>
          <li>To respond to your queries, corrections, contributions and takedown requests.</li>
          <li>To display and measure advertising that keeps the platform free.</li>
          <li>To monitor for security incidents, abuse, spam and technical errors.</li>
          <li>To understand which subjects and features are most useful and to plan new content.</li>
          <li>To comply with applicable legal obligations.</li>
        </ul>

        <h3>5. Sharing and Disclosure of Information</h3>
        <p>We do not sell your personal information. We may share information only in the following limited situations:</p>
        <ul>
          <li><strong>Service providers and advertising partners:</strong> such as Google AdSense, hosting, analytics and email providers, who process information on our behalf or as independent controllers under their own policies.</li>
          <li><strong>Legal requirements:</strong> where we are required to disclose information to comply with a law, regulation, legal process or enforceable government request.</li>
          <li><strong>Protection of rights:</strong> where disclosure is necessary to protect our rights, the safety of users or the public, or to investigate fraud or security issues.</li>
          <li><strong>Business transfer:</strong> if the website or its assets are transferred or merged, information may be transferred as part of that transaction.</li>
        </ul>

        <h3>6. Data Retention</h3>
        <p>We keep contact and contribution messages only for as long as needed to respond to and resolve them, and then for a reasonable period for record-keeping. Automatically collected technical and analytics data is retained in aggregate form for as long as necessary for the purposes described in this policy. Advertising partners retain data according to their own retention policies.</p>

        <h3>7. Data Security</h3>
        <p>We take reasonable technical and organisational measures to protect information, including serving the website over HTTPS. However, no method of transmission over the internet or electronic storage is completely secure, and we cannot guarantee absolute security.</p>

        <h3>8. Your Rights and Choices</h3>
        <p>Depending on your location, you may have the right to:</p>
        <ul>
          <li>Request access to the personal information we hold about you.</li>
          <li>Request correction or deletion of your personal information.</li>
          <li>Object to or restrict certain processing, and withdraw consent where processing is based on consent.</li>
          <li>Opt out of personalised advertising (see section 3).</li>
          <li>Lodge a complaint with your local data protection authority.</li>
        </ul>
        <p>To exercise any of these rights, email us at <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a>. We will respond within a reasonable period and may need to verify your request.</p>

        <h3>9. Children's Privacy</h3>
        <p>axomexam.in is intended for candidates preparing for competitive examinations. We do not knowingly collect personal information from children under 13 (or the minimum age applicable in your country). If a parent or guardian believes that a child has provided personal information, please contact us and we will delete it.</p>

        <h3>10. Third-Party Links</h3>
        <p>Some pages link to external websites such as official recruitment portals, app stores or reference sources. We are not responsible for the privacy practices or content of those websites, and we encourage you to read their privacy policies before using them.</p>

        <h3>11. International Data Transfers</h3>
        <p>Our service providers, including Google, may process and store information in countries other than your own. Where required, such transfers are carried out using appropriate safeguards as described in the providers' own privacy policies.</p>

        <h3>12. Changes to This Privacy Policy</h3>
        <p>We may update this policy from time to time to reflect changes in our practices, technology or legal requirements. The latest version will always be available on this page, and the "Last updated" date below will be revised. Continued use of the website after changes means you accept the updated policy.</p>

        <h3>13. Contact Us</h3>
        <p>If you have any questions, concerns or requests about this Privacy Policy or your information, please contact us:</p>
        <ul>
          <li><strong>Email:</strong> <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a></li>
          <li><strong>Contact page:</strong> <a href="/contact/">axomexam.in/contact</a></li>
        </ul>
        <p style="margin-top:20px; padding-top:14px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>Last updated:</strong> 20 September 2026 &middot; Publisher: axomexam.in</p>
      `;else if(t==="terms")s=a?"নীতি আৰু চৰ্তসমূহ":"Terms & Conditions",n=a?"axomexam.in ৰ ৱেবছাইট, অধ্যয়ন টোকা, মক টেষ্ট আৰু ডাউনল'ডসমূহ ব্যৱহাৰ কৰাৰ নিয়ম আৰু চৰ্তসমূহ।":"The rules and conditions for using the axomexam.in website, study notes, mock tests and downloads.",o=a?`
        <p>এই ৱেবছাইটত প্ৰৱেশ কৰি ব্ৰাউজ কৰিলে আপুনি তলত উল্লেখ কৰা নীতি আৰু চৰ্তসমূহ মানি লোৱা বুলি ধৰা হয়। এই চৰ্তসমূহে আপুনি সামগ্ৰীৰ সৈতে কি কৰিব পাৰে, ছাইটে কি নিশ্চয়তা দিয়ে আৰু কি নিদিয়ে, আৰু বিজ্ঞাপন তথা বাহ্যিক লিংকৰ সৈতে সম্পৰ্ক কেনেকুৱা তাক ব্যাখ্যা কৰে।</p>

        <h3>1. সামগ্ৰীৰ ব্যৱহাৰ</h3>
        <ul>
          <li>অনুশীলন প্ৰশ্ন, টোকা আৰু মক টেষ্ট নিজৰ পৰীক্ষাৰ প্ৰস্তুতিৰ বাবে পঢ়িব আৰু ব্যৱহাৰ কৰিবলৈ বিনামূলীয়া।</li>
          <li>ব্যক্তিগত অধ্যয়নৰ বাবে আপুনি পৃষ্ঠা ছপা বা সংৰক্ষণ কৰিব পাৰে।</li>
          <li>লিখিত অনুমতি অবিহনে সমল অন্য ৱেবছাইট বা এপত পুনৰ প্ৰকাশ কৰা বা বিক্ৰী কৰা নিষিদ্ধ।</li>
          <li>সমলৰ কোনো অংশ পুনৰ লিখি বা সম্পাদনা কৰি নিজৰ নামত প্ৰকাশ কৰা নিষিদ্ধ।</li>
        </ul>

        <h3>2. তথ্যৰ শুদ্ধতা আৰু দায়বদ্ধতা</h3>
        <ul>
          <li>উত্তৰ আৰু ব্যাখ্যা শুদ্ধ ৰাখিবলৈ প্ৰতিটো প্ৰচেষ্টা কৰা হয়, তথাপিও ত্ৰুটি থাকিব পাৰে।</li>
          <li>সামগ্ৰী সাধাৰণ প্ৰস্তুতিৰ বাবে দিয়া হয়, ই কোনো চৰকাৰী প্ৰশ্নকাকত নহয়।</li>
          <li>কোনো প্ৰামাণিক তথ্যৰ বাবে সদায় চৰকাৰী জাননী বা গেজেটৰ ওপৰত নিৰ্ভৰ কৰক।</li>
          <li>সামগ্ৰীৰ ওপৰত ভিত্তি কৰি লোৱা যিকোনো সিদ্ধান্ত আপোনাৰ নিজা বিবেচনাধীন।</li>
        </ul>

        <h3>3. বিজ্ঞাপন আৰু বাহ্যিক লিংক</h3>
        <ul>
          <li>ছাইটখন বিজ্ঞাপনেৰে চলি থাকে, যিয়ে অধ্যয়ন সামগ্ৰী বিনামূলীয়া ৰাখে।</li>
          <li>বিজ্ঞাপন আৰু সম্পাদকীয় সিদ্ধান্ত সম্পূৰ্ণ পৃথক; কোনো বিজ্ঞাপনদাতাক সমলত স্থান দিয়া নহয়।</li>
          <li>অন্য ৱেবছাইটলৈ লিংক কেৱল সুবিধাৰ বাবে দিয়া হয়; তেওঁলোকৰ সমল বা নীতি axomexam ৰ নিয়ন্ত্ৰণত নাই।</li>
        </ul>

        <h3>4. প্ৰায়ে সোধা প্ৰশ্ন</h3>
        <p><strong>axomexam ব্যৱহাৰ কৰিবলৈ মই পইচা দিব লাগিব নেকি?</strong> নালাগে। অনুশীলন প্ৰশ্ন, টোকা, মক টেষ্ট আৰু PDF বিনামূলীয়া। ছাইটখন বিজ্ঞাপনেৰে চলি থাকে, যিয়ে সামগ্ৰী বিনামূলীয়া ৰাখে।</p>
        <p><strong>মই মোৰ নিজা ছাইট বা এপত সমল পুনৰ ব্যৱহাৰ কৰিব পাৰিম নেকি?</strong> নিজৰ পৰীক্ষাৰ প্ৰস্তুতিৰ বাবে আপুনি পৃষ্ঠা পঢ়িব, ছপা কৰিব আৰু সংৰক্ষণ কৰিব পাৰে। সমল পুনৰ প্ৰকাশ বা বিক্ৰী কৰিবলৈ প্ৰথমে লিখিত অনুমতি লাগে।</p>
        <p><strong>একাউণ্ট লাগে নেকি?</strong> ছাইটৰ কোনো অংশৰ বাবেই একাউণ্ট নালাগে। ছাইন আপ বা লগইন কৰিবলৈ একো নাই।</p>
        <p><strong>ভুল পালে মই কি কৰিম?</strong> পৃষ্ঠাৰ লিংক আৰু সংশোধন <a href="/submit/">প্ৰশ্ন আগবঢ়াওক</a> পৃষ্ঠাৰ জৰিয়তে পঠিয়াওক। সংশোধনসমূহ যাচাই কৰি নিশ্চিত হ'লে প্ৰয়োগ কৰা হয়।</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>শেষ হালনাগাদ:</strong> 20 ছেপ্তেম্বৰ 2026 &middot; প্ৰকাশক: axomexam.in</p>
      `:`
        <p>By accessing and browsing <strong>axomexam.in</strong>, you accept and agree to the following Terms and Conditions. These terms explain what you may do with the material and what the site does and does not promise.</p>

        <h3>1. Content Usage</h3>
        <ul>
          <li>Practice questions, notes and mock tests are free to read and use for your own exam preparation.</li>
          <li>You may print or save pages for personal study.</li>
          <li>Republishing the content on another website or app, or selling it, is not allowed without written permission.</li>
        </ul>

        <h3>2. Accuracy &amp; Liability</h3>
        <ul>
          <li>Every effort is made to keep answers and explanations correct, but errors can still occur.</li>
          <li>The material is provided for general preparation and is not an official question paper.</li>
          <li>For anything authoritative, always rely on the official notification or gazette.</li>
        </ul>

        <h3>3. Advertising and Links</h3>
        <ul>
          <li>The site is supported by advertising, which keeps the material free.</li>
          <li>Links to other websites are provided for convenience; their content is not controlled by axomexam.</li>
        </ul>

        <h3>4. Frequently Asked Questions</h3>
        <p><strong>Do I have to pay to use axomexam?</strong> No. The practice questions, notes, mock tests and PDFs are free. The site is supported by advertising, which is what keeps the material free.</p>
        <p><strong>Can I reuse the content on my own site or app?</strong> You may read, print and save pages for your own exam preparation. Republishing or selling the content needs written permission first.</p>
        <p><strong>Do I need an account?</strong> No account is needed for any part of the site. There is nothing to sign up for and no login.</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>Last updated:</strong> 20 September 2026 &middot; Publisher: axomexam.in</p>
      `;else if(t==="disclaimer")s=a?"দায়মুক্তি":"Disclaimer",n=a?"axomexam.in ৰ সীমা, চৰকাৰী সংস্থাৰ সৈতে সম্পৰ্কহীনতা আৰু অধ্যয়ন সামগ্ৰী ব্যৱহাৰৰ চৰ্তসমূহ।":"The scope of axomexam.in, its non-affiliation with government bodies, and the terms on which its study material is used.",o=a?`
        <p><strong>https://axomexam.in</strong> ত প্ৰকাশিত সকলো সমল আৰু প্ৰশ্ন-সংগ্ৰহ সৎ বিশ্বাসেৰে আৰু কেৱল সাধাৰণ শিক্ষা, একাডেমিক আৰু প্ৰতিযোগিতামূলক পৰীক্ষাৰ প্ৰস্তুতিৰ উদ্দেশ্যত প্ৰকাশ কৰা হৈছে। তলৰ দায়মুক্তিয়ে ইয়াত প্ৰকাশিত সামগ্ৰীৰ সীমা স্পষ্ট কৰে।</p>

        <h3>1. চৰকাৰী সংস্থাৰ সৈতে সম্পৰ্কহীনতা</h3>
        <p>axomexam.in এক স্বতন্ত্ৰ ব্যক্তিগত শিক্ষামূলক ৱেবছাইট। ই অসম চৰকাৰ, APSC, SLPRB, ৰাজ্যিক নিয়োগ পৰিষদ বা কোনো চৰকাৰী পৰীক্ষা সংস্থাৰ সৈতে সংযুক্ত, পৃষ্ঠপোষিত বা অনুমোদিত <strong>নহয়</strong>। পৰীক্ষাৰ্থীসকলে সদায় চৰকাৰী নিয়োগ গেজেটৰ সৈতে মিলাই পৰীক্ষা কৰিব লাগে।</p>

        <h3>2. শিক্ষামূলক ব্যৱহাৰ</h3>
        <ul>
          <li>অনুশীলন প্ৰশ্ন আৰু টোকা কেৱল সাধাৰণ পৰীক্ষাৰ প্ৰস্তুতিৰ বাবে প্ৰকাশ কৰা হয়।</li>
          <li>এইবোৰ চৰকাৰী প্ৰশ্নকাকত নহয় আৰু পৰীক্ষাত অহাৰ কোনো নিশ্চয়তা নাই।</li>
          <li>পৰীক্ষাৰ ধৰণ বা পাঠ্যক্ৰম সলনি হ'লে পুৰণি তথ্য ভুল হ'ব পাৰে।</li>
          <li>কোনো প্ৰামাণিক তথ্যৰ বাবে সদায় চৰকাৰী জাননী বা গেজেট চাওক।</li>
        </ul>

        <h3>3. তথ্যৰ শুদ্ধতা আৰু সীমাবদ্ধতা</h3>
        <ul>
          <li>প্ৰকাশৰ আগতে সমল মানক প্ৰসংগ সামগ্ৰীৰ সৈতে মিলাই পৰীক্ষা কৰা হয়।</li>
          <li>তথাপিও ত্ৰুটি থাকিব পাৰে; সংশোধন <a href="/submit/">প্ৰশ্ন আগবঢ়াওক</a> পৃষ্ঠাৰ জৰিয়তে পঠিয়াব পাৰে।</li>
          <li>অধ্যয়ন সামগ্ৰী আৰু মক অনুশীলনৰ ব্যৱহাৰ আপোনাৰ নিজা বিবেচনাধীন।</li>
        </ul>

        <h3>4. প্ৰায়ে সোধা প্ৰশ্ন</h3>
        <p><strong>axomexam এখন চৰকাৰী ৱেবছাইট নেকি?</strong> নহয়। axomexam এখন স্বতন্ত্ৰ অধ্যয়ন ছাইট। ই অসম চৰকাৰ, APSC, SLPRB বা কোনো নিয়োগ পৰিষদৰ সৈতে সংযুক্ত বা অনুমোদিত নহয়।</p>
        <p><strong>অনুশীলন প্ৰশ্নবোৰ চৰকাৰী প্ৰশ্নকাকত নেকি?</strong> নহয়। এইবোৰ অনুশীলনৰ বাবে লিখা আৰু চৰকাৰী প্ৰশ্নকাকত নহয়। প্ৰামাণিক তথ্যৰ বাবে সদায় চৰকাৰী জাননী বা গেজেট চাওক।</p>
        <p><strong>ভুল পালে মই কি কৰিম?</strong> পৃষ্ঠাৰ লিংক আৰু সংশোধন <a href="/submit/">প্ৰশ্ন আগবঢ়াওক</a> পৃষ্ঠাৰ জৰিয়তে পঠিয়াওক। জনোৱা সংশোধনসমূহ মানক প্ৰসংগৰ সৈতে মিলাই যাচাই কৰি নিশ্চিত হ'লে প্ৰয়োগ কৰা হয়।</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>শেষ হালনাগাদ:</strong> 20 ছেপ্তেম্বৰ 2026 &middot; প্ৰকাশক: axomexam.in</p>
      `:`
        <p>All content and question banks on <strong>https://axomexam.in</strong> are published in good faith and solely for general educational and competitive examination preparation purposes.</p>

        <h3>1. Non-Affiliation with Government Authorities</h3>
        <p>axomexam.in is an independent private educational website. It is <strong>NOT</strong> affiliated with, sponsored by, or endorsed by the Government of Assam, APSC, SLPRB, State Recruitment Boards, or any governmental testing agency. Candidates must always cross-reference with official state recruitment gazettes.</p>

        <h3>2. Educational Use</h3>
        <ul>
          <li>Practice questions and notes are published for general exam preparation only.</li>
          <li>They are not official question papers and carry no guarantee of appearing in an exam.</li>
          <li>For anything authoritative, always check the official notification or gazette.</li>
          <li>Use of the study material and mock practice is at your own discretion.</li>
        </ul>

        <h3>3. Frequently Asked Questions</h3>
        <p><strong>Is axomexam an official government website?</strong> No. axomexam is an independent study site. It is not run by, connected to, or endorsed by the Government of Assam, APSC, SLPRB or any recruitment board.</p>
        <p><strong>Are the practice questions official question papers?</strong> No. They are written for practice and are not official papers. For anything authoritative, always check the official notification or gazette.</p>
        <p><strong>What should I do if I find a mistake?</strong> Send the page link and the correction through the <a href="/submit/">Submit Q&amp;A</a> page. Reported corrections are checked against standard reference material and applied once confirmed.</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>Last updated:</strong> 20 September 2026 &middot; Publisher: axomexam.in</p>
      `;else if(t==="editorial-policy")s=a?"সম্পাদকীয় নীতি":"Editorial Policy",n=a?"অসমৰ প্ৰতিযোগিতামূলক পৰীক্ষাৰ বাবে axomexam.in ৰ দ্বিভাষিক অধ্যয়ন সামগ্ৰী কেনেদৰে পৰিকল্পনা, লিখন, তথ্য-যাচাই, পৰ্যালোচনা আৰু সংশোধন কৰা হয়।":"How axomexam.in plans, writes, fact-checks, reviews and corrects its bilingual study material for Assam competitive examinations.",o=a?`
        <p><strong>axomexam.in</strong> এ অসম ৰাজ্যিক নিযুক্তি পৰীক্ষা আৰু অসমত জনপ্ৰিয় কেন্দ্ৰীয় পৰীক্ষাসমূহৰ বাবে বিনামূলীয়া দ্বিভাষিক অধ্যয়ন সামগ্ৰী প্ৰকাশ কৰে। এই পৃষ্ঠাই ব্যাখ্যা কৰে যে সামগ্ৰী কেৱে প্ৰস্তুত কৰে, কেনেদৰে পৰীক্ষা কৰা হয়, কি উৎস ব্যৱহাৰ কৰা হয়, ভুল কেনেদৰে সংশোধন কৰা হয়, আৰু বিজ্ঞাপনক সম্পাদকীয় সিদ্ধান্তৰ পৰা কেনেদৰে পৃথক ৰখা হয়। এই নীতি এই ৱেবছাইটত প্ৰকাশিত প্ৰতিটো প্ৰশ্ন-সংগ্ৰহ, মক টেষ্ট, বিগত বৰ্ষৰ প্ৰশ্নকাকত, ই-বুক, PDF নোট আৰু প্ৰবন্ধৰ ক্ষেত্ৰত প্ৰযোজ্য।</p>

        <h2>সামগ্ৰী কেৱে প্ৰস্তুত কৰে</h2>
        <p>সামগ্ৰী <a href="/editorial-team/">axomexam সম্পাদকীয় দল</a>এ পৰিকল্পনা আৰু পৰ্যালোচনা কৰে, যিয়ে কেৱল এই মঞ্চৰ অধ্যয়ন সামগ্ৰীত কাম কৰে। প্ৰকাশৰ আগতে প্ৰতিটো পৃষ্ঠা এজন বিষয়-পৰ্যালোচকে আৰু অসমীয়া পাঠৰ বাবে এজন ভাষা-পৰ্যালোচকে পৰীক্ষা কৰে। কোনো কোচিং প্ৰতিষ্ঠান, প্ৰকাশক বা পৰীক্ষা প'ৰ্টেলৰ সামগ্ৰী অন্তৰ্ভুক্ত কৰাৰ বিনিময়ত আমি ধন লোৱা নাই, আৰু কোনো পৃষ্ঠপোষকতা কৰা পৃষ্ঠাক অধ্যয়ন সামগ্ৰী হিচাপে উপস্থাপন কৰা নহয়।</p>

        <h2>এখন পৃষ্ঠা কেনেদৰে সৃষ্টি কৰা হয়</h2>
        <ol>
          <li><strong>পাঠ্যক্ৰমৰ মিল।</strong> প্ৰতিটো শিতান প্ৰথমে সংশ্লিষ্ট পৰীক্ষাৰ চৰকাৰী পাঠ্যক্ৰম বা জাননীৰ সৈতে মিলাই লোৱা হয়, যাতে পৃষ্ঠাত থকা বিষয়বোৰ প্ৰকৃততে প্ৰশ্নকাকতত অহা বিষয় হয়।</li>
          <li><strong>খচৰা প্ৰস্তুত।</strong> প্ৰশ্ন, উত্তৰ আৰু ব্যাখ্যা সহজ ভাষাত লিখা হয়। সংখ্যাগত বা যুক্তিৰ প্ৰশ্নত কেৱল চূড়ান্ত উত্তৰ নহয়, কামৰ ধাপবোৰো দেখুওৱা হয়। ইংৰাজী আৰু অসমীয়া সংস্কৰণ একেলগে প্ৰস্তুত কৰা হয় যাতে দুয়োটা সংস্কৰণে একে সামগ্ৰী সামৰি লয়।</li>
          <li><strong>তথ্য-যাচাই।</strong> তথ্য, তাৰিখ, নাম আৰু সংখ্যাগত উত্তৰ চৰকাৰী জাননী আৰু চৰকাৰী প'ৰ্টেল, ৰাজহুৱা বিগত বৰ্ষৰ প্ৰশ্নকাকত, আৰু মানক বিদ্যালয় বা প্ৰসংগ সামগ্ৰীৰ সৈতে মিলাই পৰীক্ষা কৰা হয়। যি তথ্য যাচাই কৰিব নোৱাৰি, তাক সত্য হিচাপে প্ৰকাশ কৰা নহয়।</li>
          <li><strong>ভাষা পৰ্যালোচনা।</strong> অসমীয়া সংস্কৰণ শুদ্ধ পাৰিভাষিক শব্দ, বানান আৰু স্বাভাৱিক প্ৰয়োগৰ বাবে পঢ়া হয়, কেৱল শব্দে শব্দে অনুবাদ নহয়। কাৰিকৰী শব্দবোৰ অসমীয়া প্ৰশ্নকাকতত ব্যৱহৃত ৰূপতেই ৰখা হয়।</li>
          <li><strong>প্ৰকাশ আৰু পুনৰ পৰ্যালোচনা।</strong> প্ৰতিটো পৃষ্ঠাত প্ৰকাশৰ তাৰিখ আৰু শেষ হালনাগাদৰ তাৰিখ থাকে। পাঠ্যক্ৰম, পৰীক্ষাৰ আৰ্হি বা চৰকাৰী জাননী সলনি হ'লে সামগ্ৰী পুনৰ পৰ্যালোচনা কৰা হয়।</li>
        </ol>

        <h2>আমি ব্যৱহাৰ কৰা উৎস</h2>
        <p>আমি প্ৰাথমিক আৰু ৰাজহুৱাভাৱে উপলব্ধ সামগ্ৰীৰ ওপৰত নিৰ্ভৰ কৰোঁ: চৰকাৰী নিযুক্তি জাননী আৰু সংশোধনী, চৰকাৰী পৰীক্ষা প'ৰ্টেল, ৰাজহুৱা বিগত বৰ্ষৰ প্ৰশ্নকাকত, আৰু মানক বিদ্যালয়-স্তৰৰ পাঠ্যপুথি। আমি অনুসৰণ কৰা চৰকাৰী প'ৰ্টেলৰ তালিকা <a href="/sources/">চৰকাৰী উৎস পৃষ্ঠা</a>ত ৰখা হৈছে।</p>
        <p>আমি বাণিজ্যিক পুথিৰ অধ্যায়, প্ৰশ্ন-সংগ্ৰহ বা ব্যাখ্যামূলক পাঠ পুনৰুত্পাদন নকৰোঁ। যি বিষয় সাধাৰণতে এটা নিৰ্দিষ্ট ধৰণে ব্যাখ্যা কৰা হয়, আমি নিজৰ ব্যাখ্যা লিখি পাঠ্যক্ৰম আৰু ৰাজহুৱা সামগ্ৰীৰ সৈতে মিলাই পৰীক্ষা কৰোঁ। তৃতীয় পক্ষৰ প্ৰকাশনৰ উল্লেখ আমাৰ নিজৰ যাচাইৰ বিকল্প নহয়।</p>

        <h2>AI সহায়ক সঁজুলিৰ ব্যৱহাৰ</h2>
        <p>অন্যান্য আধুনিক প্ৰকাশকৰ দৰেই আমি পাঠ খচৰা, সজ্জিত কৰা আৰু অনুবাদ কৰাত সহায় কৰিবলৈ ছফ্টৱেৰ, যাৰ ভিতৰত AI ভাষা সঁজুলিও আছে, ব্যৱহাৰ কৰোঁ। এই সঁজুলিবোৰ কেৱল খচৰা সহায়ক হিচাপেহে ব্যৱহাৰ কৰা হয়। প্ৰতিটো প্ৰকাশিত পৃষ্ঠা লাইভ হোৱাৰ আগতে এজন ব্যক্তিয়ে পৰ্যালোচনা কৰে, তথ্য ওপৰত বৰ্ণনা কৰা উৎসৰ সৈতে যাচাই কৰা হয়, আৰু প্ৰকাশিত সমলৰ দায়িত্ব সম্পাদকীয় দলৰ। আমি পৰ্যালোচনা নকৰা যন্ত্ৰ-আউটপুট স্বয়ংক্ৰিয়ভাৱে প্ৰকাশ নকৰোঁ, আৰু পৰীক্ষাৰ জাননী, তাৰিখ বা ফলাফল সৃষ্টি কৰিবলৈ AI সঁজুলি ব্যৱহাৰ নকৰোঁ।</p>

        <h2>শুদ্ধতা, সংশোধন আৰু হালনাগাদ</h2>
        <p>পৰীক্ষাৰ বিৱৰণ সঘনাই সলনি হয়। যদি আপুনি ভুল উত্তৰ, পুৰণি তথ্য, ভাঙা লিংক বা অনুবাদৰ ভুল পায়, তেন্তে পৃষ্ঠাৰ ঠিকনা আৰু শুদ্ধ তথ্যসহ <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a> লৈ লিখক। আমি প্ৰতিটো অভিযোগ উৎসৰ সৈতে যাচাই কৰি পৃষ্ঠা সলনি কৰোঁ, আৰু দুই-তিনি কৰ্মদিৱসৰ ভিতৰত উত্তৰ দিবলৈ চেষ্টা কৰোঁ। সংশোধন লাইভ পৃষ্ঠাত কৰা হয় আৰু শেষ হালনাগাদৰ তাৰিখ সলনি কৰা হয়। প্ৰধান পৰিৱৰ্তনৰ ৰেকৰ্ড <a href="/updates/">সমল হালনাগাদ পৃষ্ঠা</a>ত ৰখা হয়।</p>
        <p>axomexam.in এখন স্বতন্ত্ৰ অধ্যয়ন সহায়িকা। ই চৰকাৰী প'ৰ্টেল নহয় আৰু কোনো নিযুক্তি ব'ৰ্ডক প্ৰতিনিধিত্ব নকৰে। আবেদন কৰাৰ আগতে যোগ্যতা, তাৰিখ আৰু পৰীক্ষাৰ আৰ্হি চৰকাৰী জাননীৰ পৰা সদায় নিশ্চিত কৰক।</p>

        <h2>বিজ্ঞাপন আৰু সম্পাদকীয় স্বাধীনতা</h2>
        <p>ৱেবছাইটটো ব্যৱহাৰ কৰিবলৈ বিনামূলীয়া আৰু বিজ্ঞাপনৰ দ্বাৰা সমৰ্থিত। বিজ্ঞাপন তৃতীয় পক্ষৰ নেটৱৰ্কে পৰিবেশন কৰে আৰু সম্পাদকীয় সমলৰ পৰা স্পষ্টভাৱে পৃথক থাকে। বিজ্ঞাপনদাতাই অধ্যয়ন সামগ্ৰী পৰ্যালোচনা, অনুমোদন বা প্ৰভাৱিত নকৰে, আৰু বিজ্ঞাপনৰ উপস্থিতি বিজ্ঞাপিত সামগ্ৰীৰ অনুমোদন নহয়।</p>
        <p>আমি ভুল পৃষ্ঠা, ৰিডাইৰেক্ট পৃষ্ঠা, সন্ধান ফলাফল বা অধ্যয়ন সামগ্ৰী নথকা অন্য স্ক্ৰীনত বিজ্ঞাপন নৰখোঁ। বিজ্ঞাপন থকা পৃষ্ঠাত ওপৰত বৰ্ণনা কৰা সম্পূৰ্ণ বিষয়বস্তু থাকে, কেৱল বিজ্ঞাপন দেখুওৱাৰ বাবে লিখা সাৰাংশ নহয়।</p>

        <h2>যোগাযোগ</h2>
        <p>এই নীতিৰ বিষয়ে প্ৰশ্ন, সংশোধনৰ অনুৰোধ আৰু অৱদান <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a> লৈ বা <a href="/contact/">যোগাযোগ পৃষ্ঠা</a>ৰ জৰিয়তে পঠিয়াব পাৰে।</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>শেষ হালনাগাদ:</strong> 23 অক্টোবৰ 2026 &middot; প্ৰকাশক: axomexam.in</p>
      `:`
        <p><strong>axomexam.in</strong> publishes free bilingual study material for Assam state recruitment examinations and for central examinations that are popular in Assam. This page explains who prepares that material, how it is checked, which sources are used, how errors are corrected, and how advertising is kept separate from editorial decisions. It applies to every question bank, mock test, previous year paper, e-book, PDF note and article published on this website.</p>

        <h2>Who prepares the content</h2>
        <p>Content is planned and reviewed by the <a href="/editorial-team/">Axomexam Editorial Team</a>, which works only on study material for this platform. Every page is checked by a subject reviewer and, for Assamese text, by a language reviewer before it is published. We do not accept payment from coaching institutes, publishers or exam portals in exchange for including their material, and no sponsored page is presented as study content.</p>

        <h2>How a page is created</h2>
        <ol>
          <li><strong>Syllabus mapping.</strong> Each section is first matched to the official syllabus or notification of the examination it supports, so that the topics on the page are the topics that the paper actually tests.</li>
          <li><strong>Drafting.</strong> Questions, answers and explanations are written in plain language. Wherever a numerical or reasoning question needs working, the steps are shown instead of only the final answer. English and Assamese versions are prepared together so that the two versions cover the same material.</li>
          <li><strong>Fact-checking.</strong> Facts, dates, names and numerical answers are cross-checked against official notifications and government portals, public previous year question papers, and standard school or reference material. A statement that cannot be verified is not published as fact.</li>
          <li><strong>Language review.</strong> The Assamese version is read for correct terminology, spelling and natural usage, not merely translated word for word. Technical terms are kept in the form used in Assamese exam papers.</li>
          <li><strong>Publishing and review.</strong> Each page carries a published date and a last-updated date. Content is reviewed again when a syllabus, exam pattern or official notification changes.</li>
        </ol>

        <h2>Sources we use</h2>
        <p>We rely on primary and publicly available material: official recruitment notifications and corrigenda, official exam portals, public previous year question papers, and standard school-level textbooks. A list of the official portals we monitor is maintained on the <a href="/sources/">official sources page</a>.</p>
        <p>We do not reproduce chapters, question banks or explanatory text from commercial books. Where a topic is commonly explained in a particular way, we write our own explanation and check it against the syllabus and public material. References to third-party publications are not used as a substitute for our own verification.</p>

        <h2>Use of AI-assisted tools</h2>
        <p>Like many modern publishers, we use software, including AI language tools, to help draft, format and translate text. These tools are used as drafting aids only. Every published page is reviewed by a person before it goes live, facts are checked against the sources described above, and the editorial team is responsible for what is published. We do not auto-publish unreviewed machine output, and we do not use AI tools to invent exam notifications, dates or results.</p>

        <h2>Accuracy, corrections and updates</h2>
        <p>Examination details change often. If you find a wrong answer, an outdated fact, a broken link or a translation error, write to <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a> with the page address and the correct information. We verify every report against a source before changing a page, and we aim to reply within two to three working days. Corrections are made on the live page and the last-updated date is changed. A record of major changes is kept on the <a href="/updates/">content updates page</a>.</p>
        <p>axomexam.in is an independent study aid. It is not a government portal and does not represent any recruitment board. Always confirm eligibility, dates and the exam pattern from the official notification before applying.</p>

        <h2>Advertising and editorial independence</h2>
        <p>The website is free to use and is supported by advertising. Advertising is served by third-party networks and is clearly distinguishable from editorial content. Advertisers do not review, approve or influence study material, and the presence of an advertisement is not an endorsement of the advertised product.</p>
        <p>We do not place advertising on error pages, redirect pages, search results or other screens that contain no study content. Pages that carry advertising contain the full topic material described above, not a summary written only to host ads.</p>

        <h2>Contact</h2>
        <p>Questions about this policy, correction requests and contributions can be sent to <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a> or through the <a href="/contact/">contact page</a>.</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>Last updated:</strong> 23 October 2026 &middot; Publisher: axomexam.in</p>
      `;else if(t==="editorial-team")s=a?"সম্পাদকীয় দল":"Editorial Team",n=a?"axomexam সম্পাদকীয় দল: axomexam.in ত প্ৰকাশিত দ্বিভাষিক অধ্যয়ন সামগ্ৰী কেৱে পৰিকল্পনা, লিখন, তথ্য-যাচাই আৰু পৰ্যালোচনা কৰে।":"The Axomexam Editorial Team: who plans, writes, fact-checks and reviews the bilingual study material published on axomexam.in.",o=a?`
        <p>axomexam.in ৰ প্ৰতিটো পৃষ্ঠা axomexam সম্পাদকীয় দলে প্ৰস্তুত আৰু পৰীক্ষা কৰে। দলটো সৰু আৰু কেৱল এই মঞ্চৰ অধ্যয়ন সামগ্ৰীত কাম কৰে। এই পৃষ্ঠাই জড়িত ভূমিকা, পৰ্যালোচনাৰ কাৰ্যপ্ৰবাহ, আৰু প্ৰতিজন অৱদানকাৰীয়ে মানি চলিবলগীয়া মানদণ্ড ব্যাখ্যা কৰে।</p>

        <h2>সম্পাদকীয় দলৰ ভূমিকা</h2>
        <ul>
          <li><strong>সমল পৰিকল্পনা আৰু পাঠ্যক্ৰমৰ মিল।</strong> চৰকাৰী জাননী আৰু পাঠ্যক্ৰম অনুসৰণ কৰে, কোন বিষয় কোন পৰীক্ষাৰ শিতানত পৰে নিৰ্ধাৰণ কৰে, আৰু পাঠ্যক্ৰমৰ পৰা বাদ পৰা সামগ্ৰী আঁতৰায়।</li>
          <li><strong>বিষয় লেখক।</strong> সাধাৰণ জ্ঞান, গণিত, সাধাৰণ বিজ্ঞান, যুক্তি, সাধাৰণ ইংৰাজী, কম্পিউটাৰ সজাগতা আৰু চলিত ঘটনাৱলীত প্ৰশ্ন, উত্তৰ আৰু ধাপে ধাপে ব্যাখ্যা প্ৰস্তুত কৰে।</li>
          <li><strong>অসমীয়া ভাষা পৰ্যালোচক।</strong> অসমীয়া সংস্কৰণৰ শুদ্ধ পাৰিভাষিক শব্দ, বানান আৰু স্বাভাৱিক প্ৰয়োগ পৰীক্ষা কৰে, আৰু ইয়াৰ পৰিসৰ ইংৰাজী সংস্কৰণৰ সৈতে মিলে নে নাই নিশ্চিত কৰে।</li>
          <li><strong>তথ্য-যাচাই আৰু গুণগত পৰ্যালোচনা।</strong> প্ৰকাশৰ আগতে তথ্য, তাৰিখ, নাম আৰু সংখ্যাগত উত্তৰ চৰকাৰী জাননী, ৰাজহুৱা প্ৰশ্নকাকত আৰু মানক প্ৰসংগ সামগ্ৰীৰ সৈতে যাচাই কৰে।</li>
          <li><strong>কাৰিকৰী পৰ্যালোচনা।</strong> পৃষ্ঠাৰ গাঁথনি, ম'বাইলত পঢ়নক্ষমতা, সন্ধান, ডাউনল'ডযোগ্য ফাইল আৰু প্ৰকাশিত পৃষ্ঠাৰ অভিগম্যতা পৰীক্ষা কৰে।</li>
        </ul>

        <h2>এখন পৃষ্ঠা কেনেদৰে পৰ্যালোচনা কৰা হয়</h2>
        <ol>
          <li>বিষয়টো চৰকাৰী পাঠ্যক্ৰম বা জাননীৰ সৈতে মিলাই লোৱা হয়।</li>
          <li>উত্তৰ আৰু ব্যাখ্যাসহ ইংৰাজী আৰু অসমীয়াত খচৰা লিখা হয়।</li>
          <li>দ্বিতীয় এজন পৰ্যালোচকে তথ্য আৰু প্ৰতিটো সংখ্যাগত বা যুক্তিৰ প্ৰশ্নৰ কাম পৰীক্ষা কৰে।</li>
          <li>অসমীয়া পাঠৰ ভাষাৰ গুণ পৰ্যালোচনা কৰা হয়।</li>
          <li>প্ৰকাশৰ তাৰিখ আৰু শেষ হালনাগাদৰ তাৰিখসহ পৃষ্ঠা প্ৰকাশ কৰা হয়, আৰু পৰীক্ষাৰ আৰ্হি সলনি হ'লে পুনৰ পৰ্যালোচনা কৰা হয়।</li>
        </ol>
        <p>AI সহায়ক খচৰাৰ নীতিকে ধৰি সম্পূৰ্ণ প্ৰক্ৰিয়া <a href="/editorial-policy/">সম্পাদকীয় নীতি</a>ত বৰ্ণনা কৰা হৈছে।</p>

        <h2>প্ৰতিজন অৱদানকাৰীয়ে মানি চলা মানদণ্ড</h2>
        <ul>
          <li>মৌলিক ব্যাখ্যা লিখক; বাণিজ্যিক পুথি বা অন্য ৱেবছাইটৰ পাঠ, প্ৰশ্ন বা নোট কপি নকৰিব।</li>
          <li>তথ্য চৰকাৰী বা ৰাজহুৱা উৎসৰ সৈতে যাচাই কৰক আৰু অযাচিত দাবীক সত্য হিচাপে উপস্থাপন নকৰিব।</li>
          <li>সংখ্যাগত আৰু যুক্তিৰ প্ৰশ্নত কেৱল উত্তৰ নহয়, কামৰ ধাপো দেখুওৱাক।</li>
          <li>ইংৰাজী আৰু অসমীয়া সংস্কৰণৰ পৰিসৰ আৰু কাঠিন্য সমান ৰাখক।</li>
          <li>জনোৱা ভুলসমূহ সময়মতে সংশোধন কৰক আৰু পৰিৱৰ্তন লিপিবদ্ধ কৰক।</li>
          <li>বিজ্ঞাপন আৰু সম্পাদকীয় সিদ্ধান্ত পৃথক ৰাখক।</li>
        </ul>

        <h2>স্বাধীনতা আৰু পুঁজি</h2>
        <p>axomexam.in স্বাধীনভাৱে পৰিচালিত আৰু ব্যৱহাৰ কৰিবলৈ বিনামূলীয়া। ই বিজ্ঞাপনৰ দ্বাৰা পুঁজিৰ যোগান ধৰে আৰু নিজৰ অধ্যয়ন সামগ্ৰীত কোনো পৰীক্ষা, কোচিং প্ৰতিষ্ঠান, পুথি বা সামগ্ৰী অন্তৰ্ভুক্ত কৰাৰ বাবে ধন লোৱা নাই। দলৰ সদস্যসকলে পৃষ্ঠপোষকতা কৰা সামগ্ৰী সম্পাদকীয় সমল হিচাপে প্ৰকাশ নকৰে।</p>

        <h2>অৱদান আৰু সংশোধন</h2>
        <p>শিক্ষক, বিষয় বিশেষজ্ঞ আৰু ভুল ধৰা পেলোৱা পৰীক্ষাৰ্থীসকলক <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a> লৈ লিখিবলৈ আমন্ত্ৰণ জনাইছোঁ। সোনকালে যাচাই কৰিব পৰাকৈ পৃষ্ঠাৰ ঠিকনা আৰু সংশোধনৰ উৎস অন্তৰ্ভুক্ত কৰিব। আপুনি <a href="/contact/">যোগাযোগ পৃষ্ঠা</a>ও ব্যৱহাৰ কৰিব পাৰে।</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>শেষ হালনাগাদ:</strong> 23 অক্টোবৰ 2026 &middot; প্ৰকাশক: axomexam.in</p>
      `:`
        <p>Every page on axomexam.in is produced and checked by the Axomexam Editorial Team. The team is small and works only on study material for this platform. This page explains the roles involved, the review workflow, and the standards every contributor agrees to follow.</p>

        <h2>Roles in the editorial team</h2>
        <ul>
          <li><strong>Content planning and syllabus mapping.</strong> Tracks official notifications and syllabi, decides which topics belong to which exam section, and retires material that is no longer part of the syllabus.</li>
          <li><strong>Subject writers.</strong> Prepare questions, answers and step-by-step explanations in General Knowledge, Mathematics, General Science, Reasoning, General English, Computer Awareness and current affairs.</li>
          <li><strong>Assamese language reviewer.</strong> Checks the Assamese version for correct terminology, spelling and natural usage, and makes sure it matches the English version in scope.</li>
          <li><strong>Fact-check and quality review.</strong> Verifies facts, dates, names and numerical answers against official notifications, public question papers and standard reference material before publishing.</li>
          <li><strong>Technical review.</strong> Checks page structure, mobile readability, search, downloadable files and accessibility of the published page.</li>
        </ul>

        <h2>How a page is reviewed</h2>
        <ol>
          <li>The topic is matched to the official syllabus or notification.</li>
          <li>A draft is written in English and Assamese with answers and explanations.</li>
          <li>A second reviewer checks the facts and the working of every numerical or reasoning question.</li>
          <li>The Assamese text is reviewed for language quality.</li>
          <li>The page is published with a published date and a last-updated date, and is revisited when the exam pattern changes.</li>
        </ol>
        <p>The full process, including our policy on AI-assisted drafting, is described in the <a href="/editorial-policy/">editorial policy</a>.</p>

        <h2>Standards every contributor follows</h2>
        <ul>
          <li>Write original explanations; do not copy text, questions or notes from commercial books or other websites.</li>
          <li>Check facts against official or public sources and do not present an unverified claim as fact.</li>
          <li>Show the working for numerical and reasoning questions, not only the answer.</li>
          <li>Keep the English and Assamese versions equivalent in coverage and difficulty.</li>
          <li>Correct reported errors promptly and record the change.</li>
          <li>Keep advertising and editorial decisions separate.</li>
        </ul>

        <h2>Independence and funding</h2>
        <p>axomexam.in is independently run and free to use. It is funded by advertising and does not accept payment for including any exam, coaching institute, book or product in its study material. Team members do not publish sponsored material as editorial content.</p>

        <h2>Contributions and corrections</h2>
        <p>Teachers, subject experts and candidates who spot an error are welcome to write to <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a>. Please include the page address and the source for the correction so that it can be verified quickly. You can also use the <a href="/contact/">contact page</a>.</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>Last updated:</strong> 23 October 2026 &middot; Publisher: axomexam.in</p>
      `;else if(t==="sources")s=a?"চৰকাৰী উৎস আৰু তথ্যসূত্ৰ":"Official Sources & References",n=a?"axomexam.in ৰ অধ্যয়ন সামগ্ৰী প্ৰস্তুত আৰু যাচাই কৰিবলৈ ব্যৱহৃত চৰকাৰী পৰীক্ষা প'ৰ্টেল, জাননী যাচাই আৰু প্ৰসংগ সামগ্ৰী।":"Official exam portals, notification checks and reference material used to prepare and verify study content on axomexam.in.",o=a?`
        <p>অধ্যয়ন সামগ্ৰী তেতিয়াহে উপযোগী হয় যেতিয়া ই চৰকাৰী পৰীক্ষাৰ সৈতে মিলে। এই পৃষ্ঠাই আমি অনুসৰণ কৰা চৰকাৰী প'ৰ্টেলৰ তালিকা দিয়ে আৰু axomexam.in ৰ সমলত প্ৰভাৱ পেলোৱাৰ আগতে এখন জাননী কেনেদৰে যাচাই কৰা হয় তাক ব্যাখ্যা কৰে। আমি এখন স্বতন্ত্ৰ ৱেবছাইট আৰু এই কোনো সংস্থাৰ সৈতে সংযুক্ত নহয়।</p>

        <h2>চৰকাৰী পৰীক্ষা প'ৰ্টেল</h2>
        <div class="axo-sources-table-wrap" style="overflow-x:auto;">
          <table class="axo-sources-table" style="width:100%; border-collapse:collapse; font-size:0.95rem;">
            <thead>
              <tr>
                <th style="text-align:left; padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">পৰীক্ষা সংস্থা</th>
                <th style="text-align:left; padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">তাত কি চাব</th>
                <th style="text-align:left; padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">চৰকাৰী প'ৰ্টেল</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">SLPRB অসম</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">অসম আৰক্ষী কনিষ্টবল আৰু উপ-পৰিদৰ্শকৰ জাননী, পাঠ্যক্ৰম, প্ৰৱেশপত্ৰ আৰু ফলাফল</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);"><a href="https://slprbassam.in/" rel="noopener nofollow" target="_blank">slprbassam.in</a></td>
              </tr>
              <tr>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">SLRC অসম</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">ADRE তৃতীয় আৰু চতুৰ্থ শ্ৰেণীৰ জাননী, পৰীক্ষাৰ আৰ্হি আৰু ফলাফল</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);"><a href="https://slrcassam.in/" rel="noopener nofollow" target="_blank">slrcassam.in</a></td>
              </tr>
              <tr>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">APSC</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">সংযুক্ত প্ৰতিযোগিতামূলক পৰীক্ষা আৰু আয়োগৰ অন্যান্য পৰীক্ষা</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);"><a href="https://apsc.nic.in/" rel="noopener nofollow" target="_blank">apsc.nic.in</a></td>
              </tr>
              <tr>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">কৰ্মচাৰী নিৰ্বাচন আয়োগ</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">CGL, CHSL, GD, MTS আৰু অন্যান্য কেন্দ্ৰীয় জাননী আৰু উত্তৰ-কুঞ্জিকা</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);"><a href="https://ssc.gov.in/" rel="noopener nofollow" target="_blank">ssc.gov.in</a></td>
              </tr>
              <tr>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">ভাৰতীয় ৰে'লৱে</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">RRB NTPC, Group D, ALP আৰু অন্যান্য ৰে'লৱে নিযুক্তি জাননী</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);"><a href="https://www.indianrailways.gov.in/" rel="noopener nofollow" target="_blank">indianrailways.gov.in</a></td>
              </tr>
              <tr>
                <td style="padding:10px;">গুৱাহাটী উচ্চ ন্যায়ালয়</td>
                <td style="padding:10px;">তৃতীয় আৰু চতুৰ্থ শ্ৰেণীৰ নিযুক্তি জাননী আৰু ফলাফল</td>
                <td style="padding:10px;"><a href="https://ghconline.gov.in/" rel="noopener nofollow" target="_blank">ghconline.gov.in</a></td>
              </tr>
            </tbody>
          </table>
        </div>

        <h2>এখন জাননী কেনেদৰে যাচাই কৰা হয়</h2>
        <ol>
          <li>আমি জাননীখন নিযুক্তি সংস্থাৰ চৰকাৰী প'ৰ্টেলত খোলোঁ, কোনো কোচিং বা বাতৰি ৱেবছাইটত নহয়।</li>
          <li>বিজ্ঞাপন নম্বৰ, পদ, খালী পদৰ সংখ্যা আৰু শেষ তাৰিখ নিযুক্তি সংস্থাই প্ৰকাশ কৰা PDF ৰ সৈতে মিলাই পৰীক্ষা কৰোঁ।</li>
          <li>প্ৰথম বিজ্ঞাপনৰ পিছত কোনো সংশোধনী বা সময় বঢ়োৱা জাননী জাৰি হৈছে নেকি পৰীক্ষা কৰোঁ।</li>
          <li>বিৱৰণ চৰকাৰী নথিপত্ৰৰ সৈতে মিলাৰ পিছতহে সংশ্লিষ্ট পৃষ্ঠা হালনাগাদ কৰোঁ।</li>
          <li>চৰকাৰী তথ্য অস্পষ্ট হ'লে অনুমানেৰে পূৰণ নকৰি পৃষ্ঠাত সেই কথা উল্লেখ কৰোঁ।</li>
        </ol>

        <h2>প্ৰসংগ সামগ্ৰী</h2>
        <p>চৰকাৰী জাননীৰ উপৰিও আমাৰ ব্যাখ্যা মানক বিদ্যালয়-স্তৰৰ পাঠ্যপুথি, ৰাজহুৱা বিগত বৰ্ষৰ প্ৰশ্নকাকত আৰু বহুলভাৱে স্বীকৃত বিষয়-প্ৰসংগৰ সৈতে যাচাই কৰা হয়। প্ৰশ্ন আৰু ব্যাখ্যা আমাৰ নিজৰ শব্দত লিখা হয়। আমি বাণিজ্যিক পুথিৰ অধ্যায় পুনৰুত্পাদন নকৰোঁ, আৰু ছাইটৰ অন্য ঠাইত কোনো পুথিৰ উল্লেখ কৰাৰ অৰ্থ ইয়াৰ পাঠ কপি কৰা বুলি দাবী নহয়।</p>

        <h2>উৎসৰ সমস্যা জনোৱা</h2>
        <p>যদি কোনো লিংক ভাঙি গৈছে, জাননী সলনি হৈছে বা কোনো পৃষ্ঠাই উৎস ভুলকৈ উল্লেখ কৰিছে, তেন্তে পৃষ্ঠাৰ ঠিকনাসহ <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a> লৈ লিখক। সংশোধন কেনেদৰে কৰা হয়, সেই বিষয়ে <a href="/editorial-policy/">সম্পাদকীয় নীতি</a>ত চাওক।</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>শেষ হালনাগাদ:</strong> 23 অক্টোবৰ 2026 &middot; প্ৰকাশক: axomexam.in</p>
      `:`
        <p>Study material is only useful if it matches the official examination. This page lists the official portals we monitor and explains how a notification is verified before it affects the content on axomexam.in. We are an independent website and are not connected to any of these organisations.</p>

        <h2>Official exam portals</h2>
        <div class="axo-sources-table-wrap" style="overflow-x:auto;">
          <table class="axo-sources-table" style="width:100%; border-collapse:collapse; font-size:0.95rem;">
            <thead>
              <tr>
                <th style="text-align:left; padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">Exam body</th>
                <th style="text-align:left; padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">What to check there</th>
                <th style="text-align:left; padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">Official portal</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">SLPRB Assam</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">Assam Police constable and sub-inspector notifications, syllabus, admit cards and results</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);"><a href="https://slprbassam.in/" rel="noopener nofollow" target="_blank">slprbassam.in</a></td>
              </tr>
              <tr>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">SLRC Assam</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">ADRE Grade III and Grade IV notifications, exam pattern and results</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);"><a href="https://slrcassam.in/" rel="noopener nofollow" target="_blank">slrcassam.in</a></td>
              </tr>
              <tr>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">APSC</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">Combined Competitive Examination and other commission examinations</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);"><a href="https://apsc.nic.in/" rel="noopener nofollow" target="_blank">apsc.nic.in</a></td>
              </tr>
              <tr>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">Staff Selection Commission</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">CGL, CHSL, GD, MTS and other central notifications and answer keys</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);"><a href="https://ssc.gov.in/" rel="noopener nofollow" target="_blank">ssc.gov.in</a></td>
              </tr>
              <tr>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">Indian Railways</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);">RRB NTPC, Group D, ALP and other railway recruitment notices</td>
                <td style="padding:10px; border-bottom:1px solid var(--border,#e2e8f0);"><a href="https://www.indianrailways.gov.in/" rel="noopener nofollow" target="_blank">indianrailways.gov.in</a></td>
              </tr>
              <tr>
                <td style="padding:10px;">Gauhati High Court</td>
                <td style="padding:10px;">Grade III and Grade IV recruitment notices and results</td>
                <td style="padding:10px;"><a href="https://ghconline.gov.in/" rel="noopener nofollow" target="_blank">ghconline.gov.in</a></td>
              </tr>
            </tbody>
          </table>
        </div>

        <h2>How a notification is verified</h2>
        <ol>
          <li>We open the notice on the official portal of the recruiting body, not on a coaching or news website.</li>
          <li>We check the advertisement number, the post, the number of vacancies and the last date against the PDF published by the recruiting body.</li>
          <li>We check whether a corrigendum or extension notice has been issued after the first advertisement.</li>
          <li>We update the relevant page only after the details match the official document.</li>
          <li>Where the official information is unclear, the page says so instead of filling the gap with a guess.</li>
        </ol>

        <h2>Reference material</h2>
        <p>Besides official notifications, our explanations are checked against standard school-level textbooks, public previous year question papers and widely accepted subject references. Questions and explanations are written in our own words. We do not reproduce chapters from commercial books, and the mention of any book elsewhere on the site is not a claim that its text has been copied.</p>

        <h2>Reporting a source problem</h2>
        <p>If a link is broken, a notification has changed or a page cites a source incorrectly, write to <a href="mailto:contact@axomexam.in" class="axo-email">contact@axomexam.in</a> with the page address. See the <a href="/editorial-policy/">editorial policy</a> for how corrections are handled.</p>

        <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>Last updated:</strong> 23 October 2026 &middot; Publisher: axomexam.in</p>
      `;else if(t==="updates"){s=a?"সমল হালনাগাদ":"Content Updates",n=a?"axomexam.in ৰ অধ্যয়ন সামগ্ৰীত কৰা সংশোধন, পাঠ্যক্ৰমৰ হালনাগাদ, নতুন শিতান আৰু সম্পাদকীয় পৰিৱৰ্তনৰ তাৰিখসহ ৰেকৰ্ড।":"A dated record of corrections, syllabus updates, new sections and editorial changes made to axomexam.in study material.";const i=a?"as":"en",l='article[data-updates="'+i+'"]';let r=e.querySelector(l);if(!r){const p=a?"/as/updates/":"/updates/",h=document.createElement("div");h.className="loader",h.textContent=d("load.loading"),e.replaceChildren(h);try{const m=await fetch(p,{cache:"no-cache"});if(!m.ok)throw new Error("Updates unavailable");if(r=new DOMParser().parseFromString(await m.text(),"text/html").querySelector(l),!r)throw new Error("Missing updates article")}catch{if(h.parentNode===e){const m=document.createElement("a");m.href=p,m.textContent=a?"পুনৰ চেষ্টা কৰক":"Try loading the updates again",h.replaceChildren(m)}return}if(h.parentNode!==e||u.lang!==i||Ce()[0]!=="updates")return}o=r.innerHTML}else o=`<p>${d(`page.${t}.p1`)}</p>`;["editorial-policy","editorial-team","sources","updates"].includes(t)&&(o+=`
        <p class="axo-editorial-links" style="margin-top:26px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); line-height:2;">
          <strong>Axomexam Editorial:</strong>
          ${[["/editorial-policy/",a?"সম্পাদকীয় নীতি":"Editorial Policy"],["/editorial-team/",a?"সম্পাদকীয় দল":"Editorial Team"],["/sources/",a?"চৰকাৰী উৎস":"Official Sources"],["/updates/",a?"সমল হালনাগাদ":"Content Updates"]].map(([l,r])=>`<a href="${l}">${r}</a>`).join(" &middot; ")}
        </p>`),e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb"><a href="/">${a?"গৃহপৃষ্ঠা":"Home"}</a><span class="bc-sep">/</span><span>${c(s)}</span></nav>
        <h1>${c(s)}</h1>
        ${n?`<p class="page-desc">${c(n)}</p>`:""}
      </div>
      <section class="section" style="padding-bottom:40px;">
        <div class="info-panel${["editorial-policy","editorial-team","sources","updates"].includes(t)?" axo-editorial-page":""}" style="background:var(--bg,#ffffff); padding:28px 24px; border-radius:18px; border:1px solid var(--border,#e2e8f0); line-height:1.75; color:var(--ink-soft,#475569); box-shadow:0 8px 24px -4px rgba(15,23,42,0.03); max-width:860px; margin:0 auto; text-align:left;">
          ${o}
        </div>
      </section>`,tt(),window.scrollTo(0,0)}function Fn(e){const t=u.lang==="as",a=t?["সমল সংশোধন","ভাঙা লিংক বা ডাউনল'ড সমস্যা","নতুন বিষয়ৰ অনুৰোধ","প্ৰশ্ন আগবঢ়াওক","কপিৰাইট / টেকডাউন অনুৰোধ","অন্যান্য"]:["Content correction","Broken link or download problem","New topic request","Contribute questions","Copyright / takedown request","Other"];e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb"><a href="/">${t?"গৃহপৃষ্ঠা":"Home"}</a><span class="bc-sep">/</span><span>${t?"যোগাযোগ কৰক":"Contact Us"}</span></nav>
        <h1>${t?"যোগাযোগ কৰক":"Contact Us"}</h1>
        <p class="page-desc">${t?"ভুল উত্তৰ জনাওক, নতুন বিষয় বিচাৰক, প্ৰশ্ন আগবঢ়াওক, বা পৰীক্ষাৰ প্ৰস্তুতিত সহায় বিচাৰক।":"Report a wrong answer, request a topic, contribute questions, or ask for help with your exam preparation."}</p>
      </div>

      <section class="section" style="padding-bottom:40px;">
        <article style="max-width:860px; margin:0 auto; line-height:1.85; color:var(--ink-soft,#475569); text-align:left;">
          <p>${t?"আমি লাভ কৰা প্ৰতিটো বাৰ্তা পঢ়োঁ আৰু সেই প্ৰতিক্ৰিয়া axomexam.in ৰ প্ৰশ্ন-সংগ্ৰহ, নোট আৰু মক টেষ্ট উন্নত কৰিবলৈ ব্যৱহাৰ কৰোঁ। আপুনি এটা ভুল উত্তৰ জনাব, নতুন এটা বিষয়ৰ পৰামৰ্শ দিব, প্ৰশ্ন আগবঢ়াব বা অধ্যয়ন সামগ্ৰীৰ বিষয়ে সোধা-পোছা কৰিব বিচাৰে নে নাই — এই পৃষ্ঠাই আমাৰ সৈতে যোগাযোগ কৰাৰ আটাইতকৈ ভাল উপায় ব্যাখ্যা কৰে।":"We read every message we receive and use the feedback to improve the question banks, notes and mock tests on axomexam.in. Whether you want to report a wrong answer, suggest a new topic, contribute questions or ask about study material, this page explains the best way to reach us."}</p>

          <h2>${t?"ইমেইল সহায়":"Email Support"}</h2>
          <p>${t?"যোগাযোগৰ আটাইতকৈ দ্ৰুত উপায় হ'ল":"The fastest way to contact us is by email at"} <a href="mailto:support@axomexam.in" class="axo-email">support@axomexam.in</a>${t?" লৈ ইমেইল। আমাক উত্তৰ দিবলৈ অনুগ্ৰহ কৰি এটা বৈধ ইমেইল ঠিকনাৰ পৰা লিখক। আমি সাধাৰণতে":". Please write from a valid email address so that we can reply. We usually respond within"} <strong>${t?"দুৰৰ পৰা তিনি কৰ্মদিৱসৰ":"two to three working days"}</strong>${t?" ভিতৰত উত্তৰ দিওঁ।":"."}</p>

          <form id="contact-form" style="margin:22px 0 10px; padding:22px; border:1px solid var(--border,#e2e8f0); border-radius:16px; background:var(--card-bg,#fff);">
            <h3 style="margin-top:0; color:var(--ink,#0f172a);">${t?"আমাক এটা বাৰ্তা পঠিয়াওক":"Send us a message"}</h3>
            <div style="margin-bottom:12px;">
              <label for="c-name" style="display:block; font-weight:700; margin-bottom:6px; color:var(--ink,#0f172a);">${t?"আপোনাৰ নাম":"Your name"}</label>
              <input id="c-name" name="name" type="text" required style="width:100%; padding:10px 12px; border:1px solid var(--border,#cbd5e1); border-radius:10px; font:inherit; box-sizing:border-box;" />
            </div>
            <div style="margin-bottom:12px;">
              <label for="c-email" style="display:block; font-weight:700; margin-bottom:6px; color:var(--ink,#0f172a);">${t?"আপোনাৰ ইমেইল":"Your email"}</label>
              <input id="c-email" name="email" type="email" required style="width:100%; padding:10px 12px; border:1px solid var(--border,#cbd5e1); border-radius:10px; font:inherit; box-sizing:border-box;" />
            </div>
            <div style="margin-bottom:12px;">
              <label for="c-subject" style="display:block; font-weight:700; margin-bottom:6px; color:var(--ink,#0f172a);">${t?"বিষয়":"Subject"}</label>
              <select id="c-subject" name="subject" style="width:100%; padding:10px 12px; border:1px solid var(--border,#cbd5e1); border-radius:10px; font:inherit; box-sizing:border-box;">
                ${a.map(n=>`<option>${n}</option>`).join("")}
              </select>
            </div>
            <div style="margin-bottom:16px;">
              <label for="c-message" style="display:block; font-weight:700; margin-bottom:6px; color:var(--ink,#0f172a);">${t?"বাৰ্তা":"Message"}</label>
              <textarea id="c-message" name="message" rows="5" required style="width:100%; padding:10px 12px; border:1px solid var(--border,#cbd5e1); border-radius:10px; font:inherit; box-sizing:border-box;"></textarea>
            </div>
            <input type="text" id="c-website" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute; left:-9999px; top:auto; width:1px; height:1px; overflow:hidden;" />
            <button type="submit" class="btn btn-primary">${t?"বাৰ্তা পঠিয়াওক":"Send message"}</button>
            <p id="contact-status" role="status" aria-live="polite" style="display:none; font-size:0.86rem; font-weight:700; margin:10px 0 0;"></p>
            <p style="font-size:0.82rem; color:#64748b; margin:10px 0 0;">${t?"আপোনাৰ বাৰ্তা পোনপটীয়াকৈ আমাৰ ছাপোৰ্ট ইনবক্সলৈ যায়। আপুনি তলৰ ঠিকনাতো ইমেইল কৰিব পাৰে:":"Your message goes straight to our support inbox. You can also email us directly at"} <a href="mailto:support@axomexam.in" class="axo-email">support@axomexam.in</a>${t?"।":"."}</p>
          </form>

          <h2>${t?"আপোনাৰ বাৰ্তাত কি অন্তৰ্ভুক্ত কৰিব":"What to Include in Your Message"}</h2>
          <ul>
            <li>${t?"<strong>সমল সংশোধনৰ বাবে:</strong> পৃষ্ঠাৰ সঠিক লিংক, প্ৰশ্ন নম্বৰ, আপুনি ভুল বুলি ভবা কথাটো, আৰু এটা চুটি কাৰণ বা উৎসসহ সঠিক উত্তৰ।":"<strong>For a content correction:</strong> the exact page link, the question number, what you believe is wrong, and the correct answer with a short reason or source."}</li>
            <li>${t?"<strong>ভাঙা লিংক বা ডাউনল'ড সমস্যাৰ বাবে:</strong> লিংকটো দেখা পোৱা পৃষ্ঠা আৰু ফাইল বা প্ৰশ্নকাকতৰ নাম।":"<strong>For a broken link or download problem:</strong> the page where the link appears and the name of the file or paper."}</li>
            <li>${t?"<strong>নতুন বিষয় অনুৰোধৰ বাবে:</strong> পৰীক্ষাৰ নাম, বিষয় আৰু আমি যোগ কৰিবলগীয়া নিৰ্দিষ্ট বিষয়টো।":"<strong>For a new topic request:</strong> the exam name, subject and the specific topic you would like us to add."}</li>
            <li>${t?"<strong>প্ৰশ্ন আগবঢ়োৱাৰ বাবে:</strong> বিষয়, প্ৰশ্ন চাৰিটা বিকল্পসহ, সঠিক বিকল্প আৰু এটা চুটি ব্যাখ্যা।":"<strong>For contributing questions:</strong> the subject, topic, questions with four options, the correct option and a brief explanation."}</li>
          </ul>

          <h2>${t?"উত্তৰৰ সময়":"Response Time"}</h2>
          <p>${t?"আমি প্ৰতিটো প্ৰামাণিক বাৰ্তাৰ উত্তৰ দুৰৰ পৰা তিনি কৰ্মদিৱসৰ ভিতৰত দিবলৈ চেষ্টা কৰোঁ। বাৰ্তাসমূহ অহা ক্ৰমত পৰিচালনা কৰা হয়, আৰু যাচাইযোগ্য উৎসসহ সমল সংশোধনসমূহ সাধাৰণতে আগতে প্ৰক্ৰিয়া কৰা হয়।":"We aim to reply to every genuine message within two to three working days. Messages are handled in the order they arrive, and content corrections that include a verifiable source are usually processed first."}</p>

          <h2>${t?"কপিৰাইট সমল জনাওক":"Report Copyright Content"}</h2>
          <p>${t?"যদি আপুনি বিশ্বাস কৰে যে axomexam.in ৰ কোনো সামগ্ৰীয়ে আপোনাৰ কপিৰাইট উলংঘা কৰিছে, পৃষ্ঠাৰ লিংক আৰু মালিকীস্বত্বৰ প্ৰমাণসহ আমালৈ ইমেইল কৰক। আমি অনুৰোধ পৰ্যালোচনা কৰি প্ৰয়োজন হ'লে সামগ্ৰী আঁতৰাব। আমি বৌদ্ধিক সম্পত্তিক সন্মান কৰোঁ আৰু বৈধ টেকডাউন অনুৰোধসমূহ তৎক্ষণাত পালন কৰোঁ।":"If you believe any material on axomexam.in infringes your copyright, email us with the page link and proof of ownership. We will review the request and remove the material if required. We respect intellectual property and act on valid takedown requests promptly."}</p>

          <h2>${t?"সাধাৰণ প্ৰশ্ন":"Common Questions"}</h2>
          <p>${t?'<strong>ফোন নম্বৰ বা লাইভ চেট আছে নেকি?</strong> ফোন নম্বৰ নাই। প্ৰতিটো পৃষ্ঠাৰ তলত থকা "আমাৰ সৈতে কথা পাতক" বুটাম ব্যৱহাৰ কৰি WhatsAppত আমাৰ সৈতে যোগাযোগ কৰিব পাৰে, অথবা সবিশেষ বা কপিৰাইট সম্পৰ্কীয় অনুসন্ধানৰ বাবে ইমেইল কৰিব পাৰে।':'<strong>Is there a phone number or live chat?</strong> There is no phone line. You can reach us on WhatsApp using the "Chat with us" button at the bottom of every page, or by email for detailed or copyright-related queries.'}</p>
          <p>${t?"<strong>মই অধ্যয়ন পৰিকল্পনা বিচাৰিব পাৰোঁ নেকি?</strong> হয়। আপুনি যি পৰীক্ষাৰ বাবে প্ৰস্তুতি চলাইছে আৰু পৰীক্ষাৰ তাৰিখ কওক, আমি আপোনাক আটাইতকৈ প্ৰাসংগিক শিতান আৰু অধ্যয়নৰ পৰামৰ্শিত ক্ৰমলৈ নিৰ্দেশ কৰিম।":"<strong>Can I request a study plan?</strong> Yes. Tell us the exam you are preparing for and the date of the exam, and we will point you to the most relevant sections and a suggested order of study."}</p>
          <p>${t?'<strong>আপোনালোকে মোৰ তথ্য শ্বেয়াৰ বা বিক্ৰী কৰে নেকি?</strong> কেতিয়াও নহয়। আপোনাৰ ইমেইল কেৱল আপোনাৰ অনুসন্ধানৰ উত্তৰ দিবলৈ ব্যৱহাৰ কৰা হয়, আমাৰ <a href="/privacy/">গোপনীয়তা নীতি</a>ত ব্যাখ্যা কৰাৰ দৰে।':'<strong>Do you share or sell my details?</strong> Never. Your email is used only to reply to your query, as explained in our <a href="/privacy/">Privacy Policy</a>.'}</p>
          <p>${t?"<strong>মই ছাইটলৈ প্ৰশ্ন আগবঢ়াব পাৰোঁ নেকি?</strong> হয়। চাৰিটা বিকল্প আৰু এটা চুটি ব্যাখ্যাসহ পঠিয়াওক, আমাৰ দলে প্ৰকাশৰ আগতে পৰ্যালোচনা কৰিব।":"<strong>Can I contribute questions to the site?</strong> Yes. Send them with four options and a short explanation, and our team will review them before publishing."}</p>

          <p style="margin-top:24px; padding-top:16px; border-top:1px solid var(--border,#e2e8f0); font-size:0.88rem; color:#64748b;"><strong>${t?"শেষ হালনাগাদ:":"Last updated:"}</strong> ${t?"20 ছেপ্তেম্বৰ 2026":"20 September 2026"} &middot; ${t?"প্ৰকাশক:":"Publisher:"} axomexam.in</p>
        </article>
      </section>
    `;const s=document.getElementById("contact-form");s&&s.dataset.bound!=="1"&&(s.dataset.bound="1",s.addEventListener("submit",async function(n){n.preventDefault();const o=document.getElementById("contact-status"),i=document.getElementById("c-website"),l=s.querySelector('button[type="submit"]'),p=u.lang==="as"?{sending:"প্ৰেৰণ হৈ আছে...",ok:"ধন্যবাদ! আপোনাৰ বাৰ্তা লাভ কৰা হৈছে। আমি দুৰৰ পৰা তিনি কৰ্মদিৱসৰ ভিতৰত উত্তৰ দিম।",fail:"প্ৰেৰণ কৰিব পৰা নগ'ল। অনুগ্ৰহ কৰি পুনৰ চেষ্টা কৰক বা support@axomexam.in লৈ ইমেইল কৰক।",net:"নেটৱৰ্ক সমস্যা। সংযোগ পৰীক্ষা কৰি পুনৰ চেষ্টা কৰক।"}:{sending:"Sending...",ok:"Thank you! Your message has been received. We usually reply within two to three working days.",fail:"Could not send. Please try again or email support@axomexam.in.",net:"Network error. Please check your connection and try again."},h=function(w,$){o&&(o.textContent=w,o.style.display="block",o.style.color=$?"#15803d":"#dc2626")},m=(document.getElementById("c-name")||{}).value||"",f=(document.getElementById("c-email")||{}).value||"",v=(document.getElementById("c-subject")||{}).value||"Website enquiry",g=(document.getElementById("c-message")||{}).value||"";if(i&&i.value){s.reset(),h(p.ok,!0);return}const y=l?l.innerHTML:"";l&&(l.disabled=!0,l.textContent=p.sending);try{const $=await(await fetch("https://api.staticforms.dev/submit",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({apiKey:"sf_304846a9720d7354070bd57c",replyTo:"support@axomexam.in",name:m.trim(),email:f.trim(),subject:"[axomexam Contact] "+v,message:"Name: "+m+`
Email: `+f+`
Subject: `+v+`

`+g})})).json();$&&$.success?(s.reset(),h(p.ok,!0)):h($&&$.message||p.fail,!1)}catch{h(p.net,!1)}finally{l&&(l.disabled=!1,l.innerHTML=y)}})),tt(),H(),window.scrollTo(0,0)}function J(e){return(e||"").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").trim()}function mt(e){return e==null?"":typeof e=="string"?e:Array.isArray(e)?e.join(" "):[e.en,e.as].filter(Boolean).map(t=>Array.isArray(t)?t.join(" "):t).join(" ")}function za(e){const t=J(e);if(t.length<2)return[];const a=[],s=typeof CONFIG<"u"?CONFIG.SEARCH_LIMIT:20;for(const n of u.topicIndex){const o=J(x({en:n.title.en})),i=J(x({as:n.title.as})),l=(n.tags||[]).filter(m=>J(m).includes(t)),r=u.searchRows?.[n.path],p=r?r.filter(m=>m.includes(t)):(n.topic.questions||[]).filter(m=>{const f=typeof m.q=="object"?mt(m.q):(m.q||m.question_en||"")+" "+(m.question_as||""),v=typeof m.a=="object"?mt(m.a):(m.a||m.answer_en||"")+" "+(m.answer_as||"");return J(f).includes(t)||J(v).includes(t)});let h=0;o.includes(t)&&(h+=5),i.includes(t)&&(h+=5),h+=l.length*3,h+=p.length*1.5,h>0&&a.push({rec:n,score:h,matchCount:p.length+l.length})}return a.sort((n,o)=>o.score-n.score).slice(0,s)}let De=null;function Fa(){return u.searchCorpusReady?Promise.resolve():De||(De=(async()=>{const e=await fetch("/data/search-questions.json",{cache:"no-cache"});if(!e.ok)throw new Error("Search HTTP "+e.status);const t=await e.json();if(!t||typeof t!="object"||Array.isArray(t))throw new Error("Invalid search index");u.searchRows=t,u.searchCorpusReady=!0})().catch(()=>{}).finally(()=>{De=null}),De)}function On(){const e=b("#master-search"),t=b("#search-results");if(!e||!t)return;let a;const s=()=>{t.hidden=!0,t.innerHTML=""},n=i=>{const l=za(i);l.length?(t.innerHTML=`
          <div class="sr-head">${d("search.results")} (${l.length})</div>
          ${l.map((r,p)=>`
            <a class="sr-item" href="/topic/${r.rec.path}" data-idx="${p}">
              <span class="chip">${c(x(r.rec.cat.name))}</span>
              <span style="display:flex; flex-direction:column; gap:2px;">
                <span class="sr-title">${c(x(r.rec.title))}</span>
                <span class="sr-sub">${c(x(r.rec.section?r.rec.section.name:r.rec.sub?r.rec.sub.name:""))} • ${r.rec.cat.id==="study-guides"?u.uiLang==="as"?"নিৰ্দেশিকা":"Guide":`${r.rec.nQuestions||0} ${d("topic.questions")}`}</span>
              </span>
            </a>`).join("")}`,t.innerHTML+=`<a class="sr-item" href="/trending" style="justify-content:center;color:var(--primary);font-weight:600;">${d("see.all")}</a>`):t.innerHTML=`<div class="sr-empty">${d("search.noresult")}</div>`,t.hidden=!1},o=i=>{clearTimeout(a);const l=i.target.value;if(l.trim().length<2){s();return}a=setTimeout(()=>{n(l),Fa().then(()=>{!t.hidden&&e.value.trim()===l.trim()&&n(l)})},180)};e.addEventListener("input",o),e.addEventListener("focus",()=>{e.value.trim().length>=2&&o({target:e})}),document.addEventListener("click",i=>{i.target.closest(".search-wrap")||s()}),t.addEventListener("click",i=>{i.target.closest("a.sr-item")&&(e.value="",s())})}function Nn(e){const a=bn.map(h=>u.categories.find(m=>m.id===h)).filter(Boolean).slice(0,6).map(h=>`<a class="sp-chip" href="/category/${h.id}">${c(x(h.name))}</a>`).join(""),s=()=>`
      <div class="sp-empty">
        <span class="sp-empty-ico" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>
        </span>
        <span>${d("search.hint")}</span>
      </div>`,n=()=>`
      <div class="sp-empty">
        <span class="sp-empty-ico is-warn" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/><path d="M8 11h6"/></svg>
        </span>
        <span>${d("search.noresult")}</span>
      </div>`;e.innerHTML=`
      <div class="page-head sp-page-head">
        <nav class="breadcrumb"><a href="/">${d("breadcrumb.home")}</a><span class="bc-sep">/</span><span>${d("tab.search")}</span></nav>
      </div>
      <div class="search-page">
        <div class="sp-hero">
          <span class="sp-hero-badge" aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>
          </span>
          <h1 class="sp-hero-title">${d("tab.search")}</h1>
          <p class="sp-hero-sub">${d("search.hint")}</p>
        </div>
        <div class="sp-bar">
          <svg class="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>
          <input type="search" id="page-search" autocomplete="off" spellcheck="false" placeholder="${d("search.placeholder")}" aria-label="${d("tab.search")}" />
          <button type="button" class="sp-clear" id="page-search-clear" aria-label="Clear search" hidden>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
          </button>
        </div>
        ${a?`<div class="sp-sugg"><span class="sp-sugg-label">${d("search.popular")}</span><div class="sp-sugg-list">${a}</div></div>`:""}
        <div class="sp-results" id="page-search-results">${s()}</div>
      </div>`;const o=b("#page-search"),i=b("#page-search-results"),l=b("#page-search-clear");let r;const p=()=>{const h=o.value.trim();if(l&&(l.hidden=!h),h.length<2){i.innerHTML=s();return}const m=za(h);if(!m.length){i.innerHTML=n();return}i.innerHTML=m.map(f=>`
        <a class="sp-topic" href="/topic/${f.rec.path}">
          <span class="sp-topic-ico" aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8"/><path d="M8 17h5"/></svg>
          </span>
          <span class="sp-topic-body">
            <span class="sp-topic-title">${c(x(f.rec.title))}</span>
            <span class="sp-topic-meta">${c(x(f.rec.section?f.rec.section.name:f.rec.sub?f.rec.sub.name:""))} • ${f.rec.cat.id==="study-guides"?u.uiLang==="as"?"নিৰ্দেশিকা":"Guide":`${f.rec.nQuestions||0} ${d("topic.questions")}`}</span>
          </span>
          <span class="chip">${c(x(f.rec.cat.name))}</span>
        </a>`).join("")};l&&l.addEventListener("click",()=>{o.value="",l.hidden=!0,o.focus(),i.innerHTML=s()}),o.addEventListener("input",()=>{clearTimeout(r);const h=o.value;l&&(l.hidden=!h.trim()),r=setTimeout(()=>{p(),Fa().then(()=>{o.value.trim()===h.trim()&&p()})},180)})}function He(){const e=b("#mobile-menu"),t=b("#mobile-backdrop"),a=b("#hamburger");e&&(e.classList.remove("open"),e.hidden=!0),t&&(t.classList.remove("open"),t.hidden=!0),a&&(a.classList.remove("open"),a.setAttribute("aria-expanded","false"))}function Oa(){const e=b("#mobile-menu"),t=b("#mobile-backdrop"),a=b("#hamburger");e&&(e.hidden=!1),t&&(t.hidden=!1),requestAnimationFrame(()=>{e&&e.classList.add("open"),t&&t.classList.add("open")}),a&&(a.classList.add("open"),a.setAttribute("aria-expanded","true"))}let je;function H(){je&&je.disconnect();const e=M(".reveal");if(!("IntersectionObserver"in window)){e.forEach(t=>t.classList.add("visible"));return}e.forEach(t=>{const a=parseInt(t.dataset.delay||"0",10);a&&(t.style.transitionDelay=`${a}ms`)}),je=new IntersectionObserver(t=>{t.forEach(a=>{a.isIntersecting&&(a.target.classList.add("visible"),je.unobserve(a.target))})},{threshold:.08,rootMargin:"0px 0px -30px 0px"}),e.forEach(t=>je.observe(t))}function c(e){return String(e??"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;").replace(/'/g,"&#39;")}function U(e){e.innerHTML=`
      <div class="page-head" style="padding:80px 0;text-align:center;">
        <h1 style="font-size:3rem;">404</h1>
        <p class="page-desc" style="margin:12px auto;">${d("page.error.sub")}</p>
        <div style="margin-top:22px;"><a class="btn btn-primary" href="/">${d("page.error.btn")}</a></div>
      </div>`}function Y(e){const t=b("#toast");t&&(t.textContent=e,t.classList.add("show"),clearTimeout(t._t),t._t=setTimeout(()=>t.classList.remove("show"),2400))}function Gn(e){e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb"><a href="/">${d("breadcrumb.home")}</a><span class="bc-sep">/</span><span>${d("tab.categories")}</span></nav>
        <h1>${d("tab.categories")}</h1>
        <p class="page-desc">${d("home.categories.sub")}</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        <div class="cat-grid">
          ${u.categories.map((t,a)=>{const s=O(t.id);return`
              <a class="cat-card reveal" href="/category/${t.id}" style="--cat:${s}" data-delay="${a*50}">
                <span class="cat-ico">${be(t.id)}</span>
                <span class="cat-meta">
                  ${fa(t.name)}
                  <span><span class="cat-count">${Re(t)}</span> ${t.id==="study-guides"?u.uiLang==="as"?"টা গাইড":"Guides":d("cat.topics")}</span>
                </span>
              </a>`}).join("")}
        </div>
      </section>`,H()}function Na(e){let t=b("#pdf-loading-overlay");t?(b("#pdf-spinner-text").textContent=e||"Generating PDF...",t.style.display="flex"):(t=document.createElement("div"),t.id="pdf-loading-overlay",t.style.cssText="position:fixed;top:0;left:0;width:100vw;height:100vh;background:rgba(15,23,42,0.8);z-index:99999;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:24px;box-sizing:border-box;backdrop-filter:blur(4px);",t.innerHTML=`
        <div style="width:48px;height:48px;border:3.5px solid rgba(255,255,255,0.15);border-top:3.5px solid #3b82f6;border-radius:50%;animation:pdfSpin 0.8s linear infinite;margin-bottom:16px;flex:0 0 auto;"></div>
        <div id="pdf-spinner-text" style="color:#ffffff;font-size:0.98rem;font-weight:700;letter-spacing:0.3px;line-height:1.6;text-align:center;max-width:min(92vw,460px);margin:0 auto;padding:0 4px;font-family:'Plus Jakarta Sans',sans-serif;word-break:break-word;overflow-wrap:anywhere;">${c(e||"Generating PDF...")}</div>
        <style>@keyframes pdfSpin{0%{transform:rotate(0deg);}100%{transform:rotate(360deg);}}</style>
      `,document.body.appendChild(t))}function Ga(){const e=b("#pdf-loading-overlay");e&&(e.style.display="none")}function _n(e){const t=b("#pdf-lang-modal");t&&t.remove();const a=document.createElement("div");a.id="pdf-lang-modal",a.className="read-modal",a.style.cssText="position:fixed;top:0;left:0;width:100vw;height:100vh;z-index:9999;display:flex;align-items:center;justify-content:center;",a.innerHTML=`
      <div class="read-modal-backdrop" style="position:absolute;top:0;left:0;width:100%;height:100%;background:rgba(15,23,42,0.7);backdrop-filter:blur(4px);"></div>
      <div class="read-modal-box pdf-pop-box" role="dialog" style="position:relative; z-index:2; width:90%; max-width:340px; padding:24px 20px; text-align:center; background:var(--bg,#ffffff); color:var(--ink,#0f172a); border-radius:20px; box-shadow:0 25px 50px -12px rgba(0,0,0,0.3); border:1px solid var(--border,#e2e8f0); animation:popIn 0.22s cubic-bezier(0.16,1,0.3,1); box-sizing:border-box; display:flex; flex-direction:column; align-items:center;">
        
        <div style="width:52px; height:52px; background:rgba(37,99,235,0.1); color:#2563eb; border-radius:14px; display:flex; align-items:center; justify-content:center; margin:0 auto 12px auto; font-size:1.6rem;">
          📄
        </div>

        <h3 style="font-size:1.15rem; font-weight:800; margin:0 0 6px 0; color:var(--ink,#0f172a); letter-spacing:-0.2px; text-align:center; width:100%;">Select PDF Language</h3>
        <p style="color:var(--ink-soft,#64748b); font-size:0.84rem; margin:0 0 20px 0; line-height:1.4; padding:0 4px; overflow:hidden; text-overflow:ellipsis; display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; text-align:center; width:100%;">
          <b>${c(x(e.title))}</b>
        </p>

        <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
          <button type="button" class="pdf-action-btn pdf-btn-as-action" id="pdf-btn-as">
            <span style="display:flex; align-items:center; gap:8px;">
              <span class="btn-indicator-dot"></span>
              অসমীয়া মাধ্যম (Assamese)
            </span>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </button>

          <button type="button" class="pdf-action-btn pdf-btn-en-action" id="pdf-btn-en">
            <span style="display:flex; align-items:center; gap:8px;">
              <span class="btn-indicator-dot" style="background:#0ea5e9;"></span>
              English Medium
            </span>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </button>

          <button type="button" id="pdf-btn-cancel" style="border:none; background:transparent; padding:8px; font-size:0.82rem; margin-top:4px; color:var(--ink-muted,#94a3b8); font-weight:700; cursor:pointer; transition:color 0.2s;">
            Cancel
          </button>
        </div>
      </div>
      
      <style>
        @keyframes popIn { 0% { transform: scale(0.9); opacity: 0; } 100% { transform: scale(1); opacity: 1; } }
        .pdf-action-btn { width: 100%; padding: 13px 16px; font-weight: 700; font-size: 0.92rem; border-radius: 12px; display: flex; align-items: center; justify-content: space-between; border: 1.5px solid transparent; cursor: pointer; transition: all 0.15s ease-in-out; outline: none; box-sizing: border-box; user-select: none; }
        .pdf-btn-as-action { background: #2563eb; color: #ffffff; box-shadow: 0 4px 14px rgba(37, 99, 235, 0.35); }
        .pdf-btn-as-action:hover { background: #1d4ed8; transform: translateY(-1px); }
        .pdf-btn-as-action:active { transform: scale(0.96); }
        .pdf-btn-en-action { background: var(--bg-subtle, #f8fafc); color: var(--ink, #0f172a); border-color: var(--border, #cbd5e1); }
        .pdf-btn-en-action:hover { background: var(--bg-soft, #f1f5f9); border-color: #2563eb; color: #2563eb; transform: translateY(-1px); }
        .pdf-btn-en-action:active { transform: scale(0.96); }
        .btn-indicator-dot { width: 8px; height: 8px; border-radius: 50%; background: #22c55e; display: inline-block; }
        [data-theme="dark"] .pdf-pop-box { background: #0f172a !important; border-color: #334155 !important; color: #f8fafc !important; }
        [data-theme="dark"] .pdf-btn-en-action { background: #1e293b !important; color: #f8fafc !important; border-color: #334155 !important; }
        [data-theme="dark"] .pdf-btn-en-action:hover { border-color: #38bdf8 !important; color: #38bdf8 !important; }
      </style>
    `,document.body.appendChild(a);const s=()=>a.remove();b("#pdf-btn-cancel",a).addEventListener("click",s),b(".read-modal-backdrop",a).addEventListener("click",s),b("#pdf-btn-as",a).addEventListener("click",n=>{n.currentTarget.style.transform="scale(0.95)",setTimeout(()=>{s(),_a(e,"as")},100)}),b("#pdf-btn-en",a).addEventListener("click",n=>{n.currentTarget.style.transform="scale(0.95)",setTimeout(()=>{s(),_a(e,"en")},100)})}async function _a(e,t){if(u.isGeneratingPdf)return;u.isGeneratingPdf=!0,Na(t==="as"?"PDF প্ৰস্তুত হৈ আছে, অনুগ্ৰহ কৰি অপেক্ষা কৰক...":"Generating PDF, please wait..."),await new Promise(S=>setTimeout(S,40));let s=e.topic.questions||[];if(!s.length)try{const S=await API.getTopic(e.cat.id,e.topic.id,e.sub&&e.sub.id,e.cat&&e.cat.contentLayout);S&&(s=Array.isArray(S)?S:S.questions||[],e.topic.questions=s)}catch(S){console.error("PDF fetch error:",S)}if(!s.length){Ga(),u.isGeneratingPdf=!1,Y(t==="as"?"এই বিষয়ত প্ৰশ্ন উপলব্ধ নহয়!":"No questions available in this topic!");return}const n=e.title[t]||e.title.as||e.title.en||e.topic.id,o=e.cat.name[t]||e.cat.name.as||e.cat.name.en||"",i=t==="as"?"অসমীয়া মাধ্যম":"English Medium",l=t==="as"?"উত্তৰ":"Answer",r=t==="as"?"ব্যাখ্যা":"Explanation",p=t==="as"?"'Noto Serif Bengali', serif":"'Plus Jakarta Sans', sans-serif",h=document.createElement("div");h.style.cssText="position:absolute; left:-9999px; top:-9999px; visibility:hidden; width:726px; font-family:"+p+";",document.body.appendChild(h);const m=s.map((S,P)=>{const j=B(S,"question",t),z=B(S,"answer",t),R=B(S,"explanation",t),N=K(S,t),Q=Te(S),we=Le(S),ne=t,ue=S.a&&typeof S.a=="object"&&S.a[ne]||S.a||S.answer,We=Array.isArray(ue)||z.includes("qa-step-line"),ce=document.createElement("div");return ce.className="qa-row",ce.style.cssText="border-bottom:1px dashed #e2e8f0; padding-bottom:4px; margin-bottom:7px; line-height:1.4; text-align:left;",We?ce.innerHTML=`
          <div style="font-size:12.8px; font-weight:700; color:#0f172a; margin-bottom:1px; text-align:left;">${P+1}. ${L(j)}</div>
          ${Q}
          ${we?$e(S,{compact:!0}):N.length?`
            <div style="font-size:11.2px; color:#475569; margin-bottom:3px; display:flex; flex-wrap:wrap; gap:12px; text-align:left; justify-content:flex-start;">
              ${N.map((Ue,F)=>{const ke=`(${String.fromCharCode(65+F)}) ${Ue}`;return`<span>${L(ke)}</span>`}).join("")}
            </div>`:""}
          <div style="font-size:12.2px; font-weight:600; color:#334155; font-family:'Noto Sans Bengali', 'Plus Jakarta Sans', sans-serif; text-align:left;">${z}</div>
          ${R?`<div style="font-size:10.5px; color:#64748b; margin-top:1px; font-family:'Noto Sans Bengali', 'Plus Jakarta Sans', sans-serif; text-align:left;"><b>${r}:</b> ${R}</div>`:""}
        `:ce.innerHTML=`
          <div style="font-size:12.8px; font-weight:500; color:#0f172a; margin-bottom:1px; text-align:left;">${P+1}. ${L(j)}</div>
          ${Q}
          ${we?$e(S,{compact:!0}):""}
          <div style="font-size:12.2px; font-weight:600; color:#334155; font-family:'Noto Sans Bengali', 'Plus Jakarta Sans', sans-serif; text-align:left;">${l}: ${L(z)}</div>
          ${R?`<div style="font-size:10.5px; color:#64748b; margin-top:1px; font-family:'Noto Sans Bengali', 'Plus Jakarta Sans', sans-serif; text-align:left;"><b>${r}:</b> ${R}</div>`:""}
        `,h.appendChild(ce),ce});await fe(h),document.fonts&&document.fonts.ready&&await Promise.race([document.fonts.ready,new Promise(S=>setTimeout(S,3e3))]);const f=m.map(S=>({html:S.outerHTML,height:S.offsetHeight+7}));h.remove();const v=[];let g=[],y=0;const w=1010;f.forEach(S=>{y+S.height>w&&g.length>0?(v.push(g),g=[S.html],y=S.height):(g.push(S.html),y+=S.height)}),g.length>0&&v.push(g);const $=v.length,A=document.createElement("div");A.id="dynamic-pdf-export-container",A.style.cssText="position:absolute; left:-9999px; top:-9999px; width:794px; background:#fff;";function T(S,P){const j=P===1,z=document.createElement("div");z.className="pdf-page-node",z.style.cssText=`
        width: 794px;
        height: 1122px;
        max-height: 1122px;
        background: #ffffff;
        color: #0f172a;
        padding: 20px 34px 14px 34px;
        box-sizing: border-box;
        position: relative;
        overflow: hidden;
        margin: 0;
        display: flex;
        flex-direction: column;
        font-family: ${p};
      `;const R=j?`
        <div style="border-bottom:2px solid #4f46e5; padding-bottom:6px; margin-bottom:4px; height:48px; box-sizing:border-box;">
          <table style="width:100%; border-collapse:collapse;">
            <tr>
              <td style="vertical-align:bottom; text-align:left;">
                <div style="font-size:15px; font-weight:800; color:#0f172a; line-height:1.2; font-family:'Noto Sans Bengali', 'Plus Jakarta Sans', sans-serif;">${c(n)}</div>
                <div style="font-size:10.5px; color:#64748b; margin-top:2px; font-family:'Noto Sans Bengali', 'Plus Jakarta Sans', sans-serif;">${c(o)} • ${t==="as"?"মুঠ বিষয়":"Total Content"}: ${s.length} | ${i}</div>
              </td>
              <td style="vertical-align:bottom; text-align:right; width:155px; white-space:nowrap; padding-right:4px;">
                ${ha}
              </td>
            </tr>
          </table>
        </div>
      `:`
        <div style="border-bottom:1.5px solid #e2e8f0; padding-bottom:6px; margin-bottom:4px; height:36px; box-sizing:border-box;">
          <table style="width:100%; border-collapse:collapse;">
            <tr>
              <td></td>
              <td style="vertical-align:bottom; text-align:right; width:155px; white-space:nowrap; padding-right:4px;">
                ${ha}
              </td>
            </tr>
          </table>
        </div>
      `;return z.innerHTML=`
        <div style="position:absolute; top:50%; left:50%; transform:translate(-50%, -50%) rotate(-35deg); display:flex; flex-direction:column; align-items:center; justify-content:center; gap:12px; pointer-events:none; user-select:none; z-index:0; opacity:0.075; width:140%;">
          <div style="width:110px; height:110px; background:#4f46e5; color:#ffffff; border-radius:24px; display:flex; align-items:center; justify-content:center; font-size:68px; font-weight:800; font-family:Arial, sans-serif;">A</div>
          <div style="font-size:58px; font-weight:800; color:#4f46e5; letter-spacing:2px; line-height:1;">axomexam.in</div>
        </div>
        ${R}
        <div style="position:relative; z-index:2; flex:1; display:flex; flex-direction:column; justify-content:flex-start; margin-top:8px; margin-bottom:8px;">
          ${S.join("")}
        </div>
        <div style="border-top:1px solid #e2e8f0; padding-top:4px; display:flex; justify-content:space-between; align-items:center; font-size:9.5px; color:#64748b; font-family:'Plus Jakarta Sans', sans-serif; position:relative; z-index:2;">
          <span>© axomexam.in — Free Educational Notes for Assam Competitive Exams</span>
          <span style="position:absolute; left:50%; transform:translateX(-50%); font-weight:700; color:#334155; font-size:10px;">— Page ${P} of ${$} —</span>
          <span>axomexam.in</span>
        </div>
      `,z}document.body.appendChild(A);try{if(await Vs(),!window.jspdf||!window.html2canvas)throw new Error("jsPDF or html2canvas library is missing.");document.fonts&&document.fonts.ready&&await Promise.race([document.fonts.ready,new Promise(F=>setTimeout(F,3e3))]);const{jsPDF:S}=window.jspdf,P=new S("p","mm","a4"),j=window.matchMedia?window.matchMedia("(max-width: 820px)").matches:!1,z=typeof navigator.deviceMemory=="number"&&navigator.deviceMemory<=4,R=j||z?1.5:2,N=v.length,Q=794*1122*R*R,ne=Math.max(1,Math.min(4,Math.floor((j||z?8e6:16e6)/Q))),ue=Math.round(1122*R);for(let F=0;F<N;F+=ne){const ke=Math.min(ne,N-F);Na(t==="as"?`PDF প্ৰস্তুত হৈ আছে (${F+1}/${N}), অনুগ্ৰহ কৰি অপেক্ষা কৰক...`:`Generating PDF (${F+1}/${N}), please wait...`),await new Promise(oe=>setTimeout(oe,0));const W=document.createElement("div");W.style.cssText="width:794px; background:#ffffff;";for(let oe=0;oe<ke;oe++){const he=T(v[F+oe],F+oe+1);he.style.margin="0",W.appendChild(he)}A.appendChild(W);let me;try{me=await window.html2canvas(W,{scale:R,useCORS:!0,allowTaint:!1,logging:!1,backgroundColor:"#ffffff"});const oe=me.width;for(let he=0;he<ke;he++){const Mt=Math.min(ue,me.height-he*ue);if(Mt<=0)break;const qe=document.createElement("canvas");qe.width=oe,qe.height=Mt,qe.getContext("2d").drawImage(me,0,he*ue,oe,Mt,0,0,oe,Mt);const zi=qe.toDataURL("image/jpeg",.9);qe.width=0,qe.height=0,F+he>0&&P.addPage("a4","p"),P.addImage(zi,"JPEG",0,0,210,297,void 0,"FAST")}}finally{me&&(me.width=0,me.height=0),me=null,W.parentNode&&W.remove()}}const We=`${e.topic.id}-${t}.pdf`;let ce=!1;const Ue=window.AxomexamApp||window.AxoApp;if(Ue&&typeof Ue.savePdf=="function")try{const F=String(P.output("datauristring")||"");Ue.savePdf(F.substring(F.indexOf(",")+1),We),ce=!0}catch(F){console.error("App PDF bridge failed:",F)}if(!ce)if(Ys())Y(t==="as"?"অ্যাপত PDF ছেভ কৰিব নোৱাৰি। Chrome ত axomexam.in খুলি ডাউনলোড কৰক।":"Can't save PDF inside the app. Open axomexam.in in Chrome and download there.");else{try{P.save(We)}catch{const ke=P.output("bloburl"),W=document.createElement("a");W.href=ke,W.download=We,W.rel="noopener",document.body.appendChild(W),W.click(),setTimeout(()=>{W.parentNode&&W.parentNode.removeChild(W),URL.revokeObjectURL(ke)},4e3)}Y(t==="as"?"PDF ডাউনলোড সফল হ'ল!":"PDF downloaded successfully!")}}catch(S){console.error("PDF generation failed:",S),Y(t==="as"?"PDF বনাব পৰা নগ'ল। অনুগ্ৰহ কৰি পুনৰ চেষ্টা কৰক।":"Failed to generate PDF. Please try again.")}finally{A.parentNode&&A.remove(),Ga(),u.isGeneratingPdf=!1}}async function Wn(e){const t=u.lang==="as";e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`;let a=[];try{a=await API.listDownloads()}catch{}e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb"><a href="/">${d("breadcrumb.home")}</a><span class="bc-sep">/</span><span>${C("page.downloads.title")}</span></nav>
        <h1>${C("page.downloads.title")}</h1>
        <p class="page-desc">${c(C("page.downloads.desc"))}</p>
      </div>

      <section class="section" style="padding-bottom:28px;">
        <div class="section-head" style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:14px;">
          <div>
            <h2>${t?"বিষয়ভিত্তিক প্ৰশ্ন-উত্তৰ PDF টোকা":"Topic-wise Q&A PDF Notes"}</h2>
            <p class="sec-sub">${t?"প্ৰতিটো বিষয়ৰ সম্পূৰ্ণ দ্বিভাষিক প্ৰশ্ন আৰু উত্তৰ PDF ৰূপত ডাউনলোড কৰক।":"Download complete bilingual questions & answers for each topic in PDF format."}</p>
          </div>
          <div style="width:100%; max-width:320px; margin:0 auto; position:relative;">
            <input type="search" id="dl-search-input" placeholder="${t?"বিষয়ৰ নামেৰে PDF সন্ধান কৰক...":"Search PDF by topic name..."}" autocomplete="off" spellcheck="false"
                   style="width:100%; padding:9px 12px 9px 36px; border-radius:20px; border:1px solid var(--border,#cbd5e1); background:var(--bg,#ffffff); color:var(--ink,#0f172a); font-size:0.85rem; outline:none; box-sizing:border-box; box-shadow:0 1px 3px rgba(0,0,0,0.05);" />
            <svg style="position:absolute; left:12px; top:50%; transform:translateY(-50%); width:15px; height:15px; color:var(--ink-soft,#64748b);" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>
          </div>
        </div>

        <div class="dl-list" id="topic-pdf-list">
          ${u.topicIndex.map((i,l)=>`
            <div class="dl-item reveal topic-dl-card" data-title="${c(mt(i.title))}" data-cat="${c(mt(i.cat.name))}" data-delay="${l%12*30}">
              <span class="dl-ico">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
              </span>
              <span class="dl-meta">
                <b>${c(x(i.title))}</b>
                <span>${c(x(i.cat.name))}${i.sub?" • "+c(x(i.sub.name)):""} • <span id="dl-count-${i.path.replace(/\//g,"-")}">${i.nQuestions||0}</span> ${i.cat.id==="study-guides"?t?"অধ্যায়":"Chapters":t?"প্ৰশ্ন":"Questions"}</span>
              </span>
              <button class="dl-btn dl-save topic-pdf-btn" data-path="${c(i.path)}" type="button" style="text-transform:none;">${t?"ডাউনলোড":"Download"}</button>
            </div>
          `).join("")}
        </div>
        <div id="dl-no-match" class="qa-empty" style="display:none; padding:30px 10px;"><p>${t?"মিল থকা PDF বিষয় পোৱা নগ'ল।":"No matching PDF topic found."}</p></div>
      </section>

      <section class="section" style="padding-bottom:44px; border-top:1px solid var(--border,#e2e8f0); padding-top:30px;">
        <div class="section-head"><div><h2>${t?"বিশেষ ই-বুক আৰু হাতে লিখা টোকা":"Special E-Books & Hand-written Notes"}</h2><p class="sec-sub">${t?"প্ৰত্যক্ষ চৰকাৰী PDF আৰু নিৰ্বাচিত অধ্যয়ন সামগ্ৰী।":"Direct official PDFs and curated study materials."}</p></div></div>
        ${a.length?`
          <div class="dl-list">
            ${a.map(i=>`
              <div class="dl-item">
                <span class="dl-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/></svg></span>
                <span class="dl-meta"><b>${c(i.name.replace(/\.pdf$/i,"").replace(/[-_]+/g," "))}</b><span>${t?"PDF দস্তাবেজ":"PDF Document"}</span></span>
                <a class="dl-btn dl-save" href="${i.url}" download target="_blank" rel="noopener" style="text-transform:none;">${t?"ডাউনলোড":"Download"}</a>
              </div>`).join("")}
          </div>`:`<div class="info-panel"><p>${t?"এতিয়ালৈ কোনো অতিৰিক্ত PDF আপলোড কৰা নাই।":"No extra manual PDF uploaded yet."}</p></div>`}
      </section>`,M(".topic-pdf-btn",e).forEach(i=>{i.addEventListener("click",()=>{const l=i.dataset.path,r=u.topicMap[l];r&&_n(r)})});const s=b("#dl-search-input"),n=M(".topic-dl-card",e),o=b("#dl-no-match");s&&s.addEventListener("input",i=>{const l=J(i.target.value);let r=0;n.forEach(p=>{const h=J(p.dataset.title),m=J(p.dataset.cat);h.includes(l)||m.includes(l)?(p.style.display="",r++):p.style.display="none"}),o&&(o.style.display=r===0?"block":"none")}),H()}function Wa(e){const t=e&&e.color;return/^#[0-9a-fA-F]{3,8}$/.test(t||"")?t:"#4f46e5"}function k(e,t){if(e==null)return"";if(typeof e=="string")return e;const a=t||u.lang||"en";return e[a]&&String(e[a]).trim()?e[a]:e.en||e.as||""}function Ua(e){if(e==null)return"";const t=String(e).split(`
`);let a="",s=!1;const n=()=>{s&&(a+="</ul>",s=!1)};return t.forEach(o=>{const i=(o||"").trim();if(!i){n();return}const l=i.match(/^[-•*]\s+(.*)$/);l?(s||(a+='<ul class="ebk-list">',s=!0),a+=`<li>${L(l[1])}</li>`):(n(),a+=`<p class="ebk-para">${L(i)}</p>`)}),n(),a}async function Un(e){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`;let t=[];try{t=await API.listBooks()}catch{t=[]}const a=n=>{e.innerHTML=`
        <div class="page-head" style="text-align:center; max-width:760px; margin:0 auto; padding:40px 16px; box-sizing:border-box;">
          <h1>${d("ebooks.title")}</h1>
          <p class="page-desc" style="margin:12px auto 0 auto; text-align:center;">${d("ebooks.sub")}</p>
        </div>
        <div class="qa-empty"><div class="big">
          <svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4h6a4 4 0 0 1 4 4v12a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v12a3 3 0 0 1 3-3h7z"/></svg>
        </div><p>${c(n||d("ebooks.empty"))}</p></div>`};if(!t.length)return a();const s=t.slice().sort((n,o)=>k(n.title,"en").localeCompare(k(o.title,"en")));e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="/">${d("breadcrumb.home")}</a><span class="bc-sep">/</span><span>${d("nav.ebooks")}</span>
        </nav>
        <h1>${d("ebooks.title")}</h1>
        <p class="page-desc">${d("ebooks.sub")}</p>
      </div>
      <section class="section" style="padding-bottom:46px;">
        <div class="ebooks-grid">
          ${s.map((n,o)=>{const i=(n.chapters||[]).length,l=Wa(n),r=k(n.title,"en"),p=k(n.subject,"en"),h=n.cover?String(n.cover):"",m=k(n.coverAlt,u.lang)||r+" e-book cover",f=h?`<img class="ebook-cover-img" src="${c(h)}" alt="${c(m)}" loading="lazy" decoding="async">`:`<span class="ebook-cover-frame" aria-hidden="true"></span>
                  <span class="ebook-cover-top">
                    <span class="ebook-cover-publisher">axomexam</span>
                    <span class="ebook-cover-tag">E-Book</span>
                  </span>
                  <span class="ebook-cover-title">
                    <span class="ebk-tt-en">${c(r)}</span>
                  </span>
                  <span class="ebook-cover-subject">${c(p)}</span>`;return`
              <a class="ebook-card reveal" href="/ebooks/${encodeURIComponent(n.id)}" style="--ebk:${l}" data-delay="${o*60}">
                <span class="ebook-cover${h?" has-photo":""}">${f}</span>
                <span class="ebook-meta">
                  <b>${c(r)}</b>
                  <span class="ebook-meta-sub"><span>${i} ${d("ebooks.chapters")}</span></span>
                  <span class="ebook-read-btn">
                    <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4h6a4 4 0 0 1 4 4v12a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v12a3 3 0 0 1 3-3h7z"/></svg>
                    ${d("ebooks.readNow")}
                  </span>
                </span>
              </a>`}).join("")}
        </div>
      </section>`,H()}function Qn(e,t,a){const s=e.chapters||[],n=String(a||"ebk-ch").replace(/[^A-Za-z0-9_-]/g,""),o=s.map((l,r)=>`
      <a class="ebk-toc-item" href="#${n}-${r}">
        <span class="ebk-toc-no">${r+1}</span>
        <span>${c(k(l.title,t))}</span>
      </a>`).join(""),i=s.map((l,r)=>`
      <section class="ebk-chapter" id="${n}-${r}">
        <h3 class="ebk-ch-title"><span class="ebk-ch-no">${r+1}</span>${c(k(l.title,t))}</h3>
        <div class="ebk-ch-body">${Ua(k(l.content,t))}</div>
      </section>`).join("");return`
      ${s.length>1?`<nav class="ebk-toc" aria-label="${c(d("ebooks.toc"))}"><h4>${d("ebooks.toc")}</h4>${o}</nav>`:""}
      <div class="ebk-chapters">${i}</div>`}let Se=null;function ae(){Se||(Se=requestAnimationFrame(Yn))}function Yn(){Se=null;const e=document.getElementById("ebk-progress-fill");if(!e)return;const t=document.documentElement,a=t.scrollHeight-window.innerHeight,s=window.pageYOffset||t.scrollTop||0,n=a>0?Math.min(100,Math.max(0,s/a*100)):0;e.style.width=n.toFixed(2)+"%",e.parentElement.setAttribute("aria-valuenow",String(Math.round(n)))}function Qa(){const e=document.getElementById("ebk-progress");e&&e.remove(),window.removeEventListener("scroll",ae),window.removeEventListener("resize",ae),Se&&(cancelAnimationFrame(Se),Se=null)}function ve(e){Qa();const t=document.createElement("div");t.id="ebk-progress",t.className="ebk-progress",t.setAttribute("role","progressbar"),t.setAttribute("aria-label",d("readProgress.label")||"Reading progress"),t.setAttribute("aria-valuemin","0"),t.setAttribute("aria-valuemax","100"),t.setAttribute("aria-valuenow","0"),e&&t.style.setProperty("--ebk",e);const a=document.createElement("span");a.id="ebk-progress-fill",t.appendChild(a),document.body.appendChild(t),window.addEventListener("scroll",ae,{passive:!0}),window.addEventListener("resize",ae),ae()}async function Vn(e,t){const a=String(t||"").replace(/[^A-Za-z0-9_-]/g,"");if(e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`,!a)return U(e);let s=null;try{s=await API.getBook(a)}catch{s=null}if(!s||!s.title||!(s.chapters&&s.chapters.length)){e.innerHTML=`
        <div class="page-head" style="text-align:center; max-width:720px; margin:0 auto; padding:40px 16px; box-sizing:border-box;">
          <h1>${d("ebooks.title")}</h1>
          <p class="page-desc" style="margin:12px auto 0 auto; text-align:center;">${d("ebooks.empty")}</p>
          <div style="margin-top:20px;"><a class="btn btn-accent" href="/ebooks">${d("ebooks.backToLib")}</a></div>
        </div>`;return}const n=s.chapters||[];let o=u.lang==="as"?"as":"en";const i=k(s.title,"en"),l=k(s.title,"as"),r=k(s.subject,"en"),p=k(s.subject,"as"),h=Wa(s),m=l&&l!==i;e.innerHTML=`
      <div class="page-head ebk-page-head">
        <nav class="breadcrumb">
          <a href="/">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="/ebooks">${d("nav.ebooks")}</a><span class="bc-sep">/</span>
          <span>${c(i)}</span>
        </nav>
      </div>
      <div class="ebk-reader" style="--ebk:${h};">
        <header class="ebk-head-card ebk-head-clean">
          <div class="ebk-head-info">
            <div class="ebk-chips">
              <span class="ebk-chip ebk-chip-solid">${c(r)}${p&&p!==r?`<span class="ebk-chip-as"> ${c(p)}</span>`:""}</span>
            </div>
            <h2 class="ebk-head-title">${c(i)}${m?`<span class="ebk-head-title-as">${c(l)}</span>`:""}</h2>
            ${s.description?`<p class="ebk-desc">${c(x(s.description)).replace(/\n/g,"<br>")}</p>`:""}
            <div class="ebk-head-meta">
              ${s.author?`<span><b>${c(x(s.author))}</b></span>`:""}
              <span>${n.length} ${d("ebooks.chapters")}</span>
              ${s.updated?`<span>${d("ebooks.updated")}: ${c(s.updated)}</span>`:""}
            </div>
          </div>
        </header>

        <div class="ebk-read-toolbar">
          <div class="lang-switch ebk-tswitch" role="group" aria-label="Reading language">
            <button type="button" class="lang-btn ${o==="as"?"active":""}" data-ebklang="as">${d("topic.lang.as")}</button>
            <button type="button" class="lang-btn ${o==="en"?"active":""}" data-ebklang="en">${d("topic.lang.en")}</button>
          </div>
        </div>

        <div id="ebk-body"></div>

        <div class="ebk-reader-foot">
          <a class="btn btn-outline btn-sm" href="/ebooks">
            <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>
            ${d("ebooks.backToLib")}
          </a>
        </div>
      </div>`;const f=b("#ebk-body");f&&(f.innerHTML=["en","as"].map(v=>`<div data-axo-lang="${v}">${Qn(s,v,v==="en"?"ebk-ch":"ebk-ch-as")}</div>`).join("")),ve(h),M(".lang-btn",e).forEach(v=>{v.addEventListener("click",()=>{const g=v.dataset.ebklang;o!==g&&(o=g,u.lang=o,document.body.setAttribute("data-lang",o),M(".lang-btn",e).forEach(y=>y.classList.toggle("active",y.dataset.ebklang===o)),ae())})})}const xe={syllabus:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M8 6h13"/><path d="M8 12h13"/><path d="M8 18h13"/><path d="M3.5 6h.01"/><path d="M3.5 12h.01"/><path d="M3.5 18h.01"/></svg>',"elementary-mathematics":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8"/><path d="M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01M8 18h4"/></svg>',"general-english":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/><path d="M9 7h6"/><path d="M9 11h6"/></svg>',"logical-reasoning":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6"/><path d="M10 21h4"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.8.7 1.1 1.5 1.1 2.7h5c0-1.2.3-2 1.1-2.7A6 6 0 0 0 12 3z"/></svg>',"assam-history-geography-culture":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M5 21V10l7-5 7 5v11"/><path d="M9.5 21v-6h5v6"/></svg>',"general-knowledge-current-affairs":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18 14 14 0 0 1 0-18z"/></svg>',default:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4h6a4 4 0 0 1 4 4v12a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v12a3 3 0 0 1 3-3h7z"/></svg>'};function Nt(e){const t=e&&e.id||"";return xe[t]?xe[t]:e&&e.type==="syllabus"?xe.syllabus:xe.default}function G(e,t){const a=t&&t.color||e&&e.color;return/^#[0-9a-fA-F]{3,8}$/.test(a||"")?a:"#4f46e5"}async function de(){if(Array.isArray(u.exams))return u.exams;let e=[];try{e=await API.listExams()}catch{e=[]}return u.exams=Array.isArray(e)?e:[],u.exams}function pe(e){return(u.exams||[]).find(t=>t.id===e)||null}function ht(e){return!!(e&&e.status==="available"&&(e.sections||[]).length)}const Ya=["assam-police","assam-police-combo","rrb-ntpc","adre-grade-3","adre-grade-4","dhs-dme-technical"];function ye(e){return!!(e&&Ya.indexOf(e.id)!==-1&&(e.sections||[]).length)}function Va(e){const t=/^\/(?:as\/)?exam-wise-mock-test\/([^/]+)/.exec(e);if(t)return!qt.includes(t[1])&&ht(pe(t[1]));const a=/^\/(?:as\/)?exams\/([^/]+)/.exec(e);if(!a||Ya.includes(a[1]))return!1;const s=pe(a[1]);return!s||ht(s)}const Ka=["adre-grade-3","adre-grade-4","assam-police","assam-police-combo","rrb-ntpc","dhs-dme-technical"];function Ja(e){const t=e?Ka.indexOf(e.id):-1;return t===-1?Ka.length:t}const Xa={};function ft(e){return!!(e&&Object.prototype.hasOwnProperty.call(Xa,e.id))}function Za(){return`<div class="info-panel" data-content-preparing="1" style="max-width:760px; margin:0 auto; background:var(--bg,#ffffff); border:1px solid var(--border,#e2e8f0); border-radius:16px; padding:22px 24px; line-height:1.8; color:var(--ink-soft,#475569); text-align:left;">
      <p style="margin:0 0 10px; font-weight:800; color:var(--ink,#0f172a); font-size:1.05rem;">${c(d("exams.topicPreparingTitle"))}</p>
      <p style="margin:0;">${c(d("exams.topicPreparingMsg"))}</p>
    </div>`}const es={};function gt(e){if(!e||es[e.id])return;es[e.id]=!0;const t=Xa[e.id]||{},a=t.titleKey||"exams.preparingTitle",s=t.msgKey||"exams.preparingMsg",n=t.okKey||"exams.preparingOk",o=b("#exam-preparing-modal");o&&o.remove();const i=document.createElement("div");i.id="exam-preparing-modal",i.className="read-modal",i.innerHTML=`
      <div class="read-modal-backdrop"></div>
      <div class="read-modal-box confirm-modal-box" role="dialog" aria-modal="true" aria-labelledby="exam-preparing-title">
        <h3 id="exam-preparing-title" style="font-size:1.12rem; margin-bottom:9px;">${c(d(a))}</h3>
        <p style="color:var(--ink-soft); font-size:.9rem; margin-bottom:18px; line-height:1.55;">${c(d(s))}</p>
        <div style="display:flex; gap:10px; justify-content:center;">
          <button class="btn btn-primary" id="exam-preparing-ok" style="flex:1;">${c(d(n))}</button>
        </div>
      </div>`,document.body.appendChild(i);const l=()=>i.remove();b("#exam-preparing-ok",i).addEventListener("click",l),b(".read-modal-backdrop",i).addEventListener("click",l)}const Kn={"assam-police":{en:"Assam Police AB & UB Constable",as:"অসম আৰক্ষী AB আৰু UB কনিষ্টবল"}};function _(e,t){const a=e?Kn[e.id]:null;return a?a[t||u.lang||"en"]||a.en:k(e&&e.title,t)}function bt(e){const t=G(e),a=_(e,"en"),s=_(e,"as"),n=k(e.subtitle,"en");return`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${I()}">${d("nav.exams")}</a><span class="bc-sep">/</span>
          <span>${c(a)}</span>
        </nav>
      </div>
      <div class="exam-soon-panel" style="--ebk:${t}">
        <span class="exam-soon-ico">${xe.default}</span>
        <h1>${c(a)}${s&&s!==a?` <span class="exam-soon-as">${c(s)}</span>`:""}</h1>
        ${n?`<p class="exam-soon-sub">${c(n)}</p>`:""}
        <span class="exam-soon-chip">${d("exams.comingSoon")}</span>
        <p class="exam-soon-msg">${c(d("exams.comingSoonMsg"))}</p>
        <a class="btn btn-accent" href="${I()}">${d("exams.backToExams")}</a>
      </div>`}function Gt(e,t){return k(e&&e.coverAlt,t)||_(e,t)||"Exam book cover"}function ts(e,t){return k(e&&e.logoAlt,t)||k(e&&e.coverAlt,t)||_(e,t)||"Exam logo"}function Jn(e,t){const a=G(e),s=_(e,"en"),n=_(e,"as"),o=k(e.subtitle,"en"),i=k(e.cardTagline,u.lang),l=ye(e),r=d(l?"exams.readNow":"exams.comingSoon"),p=J(s+" "+n+" "+o),h=e.cover?String(e.cover):"",m=l?"":`<span class="exam-soon-badge">${c(d("exams.comingSoon"))}</span>`,f=h?`<img class="ebook-cover-img" src="${c(h)}" alt="${c(Gt(e,u.lang))}" loading="lazy" decoding="async">${m}`:`<span class="ebook-cover-frame" aria-hidden="true"></span>
          <span class="ebook-cover-top">
            <span class="ebook-cover-publisher">axomexam</span>
            <span class="ebook-cover-tag">${c(d(l?"nav.exams":"exams.comingSoon"))}</span>
          </span>
          <span class="ebook-cover-title">
            <span class="ebk-tt-en">${c(s)}</span>
            ${n&&n!==s?`<span class="ebk-tt-as">${c(n)}</span>`:""}
          </span>
          <span class="ebook-cover-subject">${c(o)}</span>
          ${m}`;return`
      <a class="ebook-card reveal exam-card ${l?"":"is-soon"}" href="${I()}/${encodeURIComponent(e.id)}" style="--ebk:${a}" data-name="${c(p)}" data-delay="${t%8*50}">
        <span class="ebook-cover${h?" has-photo":""}">${f}</span>
        <span class="ebook-meta">
          <b>${c(s)}</b>
          <span class="ebook-meta-sub">${n&&n!==s?`<span class="ebk-tt-as">${c(n)}</span>`:`<span>${c(o)}</span>`}</span>
          ${i?`<span class="ebook-meta-tags">${c(i)}</span>`:""}
          <span class="ebook-read-btn">${c(r)}</span>
        </span>
      </a>`}const vt={trophy:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 21h8"/><path d="M12 17v4"/><path d="M7 4h10v6a5 5 0 0 1-10 0z"/><path d="M7 6H4v2a3 3 0 0 0 3 3"/><path d="M17 6h3v2a3 3 0 0 1-3 3"/></svg>',award:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="9" r="5"/><path d="m8.5 13.5-1.5 8 5-3 5 3-1.5-8"/></svg>',calendar:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',book:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/></svg>',user:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6 8-6s8 2 8 6"/></svg>',atom:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="1.6"/><ellipse cx="12" cy="12" rx="9" ry="3.4"/><ellipse cx="12" cy="12" rx="9" ry="3.4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.4" transform="rotate(120 12 12)"/></svg>',map:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-5.5-7-11a7 7 0 0 1 14 0c0 5.5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',globe:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18 14 14 0 0 1 0-18z"/></svg>',flag:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 22V2"/><path d="M5 3c4 0 4 3 8 3s4-3 8-3v10c-4 0-4-3-8-3s-4 3-8 3"/></svg>',shield:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',coins:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="7" rx="7" ry="3"/><path d="M5 7v10c0 1.7 3.1 3 7 3s7-1.3 7-3V7"/><path d="M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/></svg>',chart:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="M7 15v3M12 10v8M17 6v12"/></svg>',leaf:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10z"/><path d="M2 21c0-3 1.85-5.36 5.08-6"/></svg>',users:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.5 3-5.5 6.5-5.5s6.5 2 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7"/><path d="M17.5 14.6c2.4.5 4 2.1 4 4.4"/></svg>',flower:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M12 2a3 3 0 0 1 0 6 3 3 0 0 1 0-6z"/><path d="M12 16a3 3 0 0 1 0 6 3 3 0 0 1 0-6z"/><path d="M2 12a3 3 0 0 1 6 0 3 3 0 0 1-6 0z"/><path d="M16 12a3 3 0 0 1 6 0 3 3 0 0 1-6 0z"/></svg>'};function Xn(e){const t=e&&e.icon||"";if(vt[t])return vt[t];if(typeof TOPIC_ICON_RULES<"u"){const a=(e&&e.id||"")+" "+(e&&e.title&&e.title.en||"");for(const[s,n]of TOPIC_ICON_RULES)if(s.test(a))return n}return typeof CATEGORY_ICON_SVG<"u"&&CATEGORY_ICON_SVG["current-affairs"]||vt.globe}function Zn(e,t){const a=e.color||"#ef4444",s=k(e.title,"en"),n=k(e.title,"as");return`
      <a class="sub-card reveal exam-sec-card" href="/current-affairs/${encodeURIComponent(e.id)}" style="--cat:${a}" data-delay="${t%8*40}">
        <span class="sub-ico"><span class="cat-svg">${Xn(e)}</span></span>
        <span class="exam-sec-txt">
          <b>${c(s)}</b>
          ${n&&n!==s?`<span class="exam-sec-as">${c(n)}</span>`:""}
          <span class="exam-sec-count" data-ca-count="${c(e.id)}" hidden></span>
        </span>
        <span class="exam-sec-arrow" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>
        </span>
      </a>`}async function eo(e){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`;let t=[];try{t=await API.listCurrentAffairs()}catch{t=[]}Array.isArray(t)||(t=[]),e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="/">${d("breadcrumb.home")}</a><span class="bc-sep">/</span><span>${d("nav.currentAffairs")}</span>
        </nav>
        <h1>${d("ca.title")}</h1>
        <p class="page-desc">${d("ca.sub")}</p>
        <p class="exams-choose">${d("ca.choose")}</p>
      </div>
      <section class="section" style="padding-bottom:46px;">
        ${t.length?`<div class="sub-grid exam-sec-grid" style="--cat:#ef4444">${t.map((a,s)=>Zn(a,s)).join("")}</div>`:`<div class="qa-empty"><div class="big">
              <svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 6h13a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6z"/><path d="M4 6V5a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/><path d="M8 10h6"/><path d="M8 13h6"/></svg>
            </div><p>${c(d("ca.empty"))}</p></div>`}
        <p class="ebooks-note">
          <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>
          ${c(d("ca.note"))}
        </p>
      </section>`,H(),ps(),us()}async function to(e,t){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`;let a=null,s=[];try{a=await API.getCurrentAffairsCategory(t)}catch{a=null}try{s=await API.listCurrentAffairsQuestions(t)}catch{return ut(e)}if(Array.isArray(s)||(s=[]),!a){e.innerHTML=`
        <div class="page-head" style="text-align:center; max-width:720px; margin:0 auto; padding:40px 16px; box-sizing:border-box;">
          <h1>${d("ca.title")}</h1>
          <p class="page-desc" style="margin:12px auto 0 auto; text-align:center;">${c(d("ca.noCategory"))}</p>
          <div style="margin-top:20px;"><a class="btn btn-accent" href="/current-affairs">${d("ca.back")}</a></div>
        </div>`;return}const n=a.color||"#ef4444",o=k(a.title,"en")||t,i=k(a.title,"as"),l=u.lang==="as"?"as":"en",r=s.length;e.innerHTML=`
      <div class="page-head ebk-page-head">
        <nav class="breadcrumb">
          <a href="/">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="/current-affairs">${d("nav.currentAffairs")}</a><span class="bc-sep">/</span>
          <span>${c(o)}</span>
        </nav>
      </div>
      <div class="ebk-reader" style="--ebk:${n};">
        <header class="ebk-head-card ebk-head-clean">
          <div class="ebk-head-info">
            <div class="ebk-chips">
              <span class="ebk-chip ebk-chip-solid">${d("nav.currentAffairs")}</span>
              <span class="ebk-chip">${d("ca.questions")}</span>
            </div>
            <h2 class="ebk-head-title">${c(o)}${i&&i!==o?`<span class="ebk-head-title-as">${c(i)}</span>`:""}</h2>
          </div>
        </header>

        <div class="ebk-read-toolbar">
          <div class="ebk-instruct">
            <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>
            ${d("ca.uploadedBy")}
          </div>
          <div class="lang-switch ebk-tswitch" role="group" aria-label="Reading language">
            <button type="button" class="lang-btn ${l==="as"?"active":""}" data-calang="as">${d("topic.lang.as")}</button>
            <button type="button" class="lang-btn ${l==="en"?"active":""}" data-calang="en">${d("topic.lang.en")}</button>
          </div>
        </div>

        <div id="ca-body"></div>

        <div class="ebk-reader-foot">
          <a class="btn btn-outline btn-sm" href="/current-affairs">
            <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>
            ${d("ca.back")}
          </a>
        </div>
      </div>`;const p=b("#ca-body"),h=a.updated||"",m=a.uploadedBy||"axomexam team";(()=>{if(!p)return;const v=["en","as"].map(w=>{const $=k(a.intro,w);return $?`<div data-axo-lang="${w}"><div class="ca-intro" style="margin:0 0 14px; padding:14px 16px; border-radius:14px; border:1px solid var(--border,#e2e8f0); background:linear-gradient(180deg, color-mix(in srgb, ${n} 9%, transparent), transparent); font-size:.92rem; line-height:1.65; color:var(--ink-soft,#334155); text-align:left;">${c($)}</div></div>`:""}).join(""),g=["en","as"].map(w=>`
        <div data-axo-lang="${w}"><div class="ca-meta" style="display:flex; flex-wrap:wrap; gap:6px 18px; margin:0 0 18px; font-size:.78rem; color:var(--ink-muted,#64748b);">
          ${h?`<span><b>${w==="as"?"আপডেট":"Updated"}:</b> ${c(h)}</span>`:""}
          <span><b>${w==="as"?"আপলোড কৰিছে":"Uploaded by"}:</b> ${c(m)}</span>
        </div></div>`).join(""),y=r?fs(s,0,!0):`<div class="qa-empty"><p>${c(d("ca.noContent"))}</p></div>`;p.innerHTML=v+g+y})(),ve(n),M(".lang-btn",e).forEach(v=>{v.addEventListener("click",()=>{const g=v.dataset.calang;u.lang=g==="en"?"en":"as",document.body.setAttribute("data-lang",u.lang),M(".lang-btn",e).forEach(y=>y.classList.toggle("active",y.dataset.calang===u.lang)),ae()})})}async function ao(e){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`;const t=await de();if(!t.length){e.innerHTML=`
        <div class="page-head" style="text-align:center; max-width:760px; margin:0 auto; padding:40px 16px; box-sizing:border-box;">
          <h1>${d("exams.title")}</h1>
          <p class="page-desc" style="margin:12px auto 0 auto; text-align:center;">${d("exams.sub")}</p>
        </div>
        <div class="qa-empty"><div class="big">
          <svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>
        </div><p>${c(d("exams.empty"))}</p></div>`;return}const a=t.slice().sort((i,l)=>{const r=ye(i)?0:1,p=ye(l)?0:1;if(r!==p)return r-p;if(r===0){const h=Ja(i),m=Ja(l);if(h!==m)return h-m}return k(i.title,"en").localeCompare(k(l.title,"en"))});e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span><span>${d("nav.exams")}</span>
        </nav>
        <h1>${d("exams.title")}</h1>
        <p class="page-desc">${d("exams.sub")}</p>
        <p class="exams-choose">${d("exams.choose")}</p>
        <div class="exams-search-wrap">
          <svg class="exams-search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>
          <input id="exam-search" type="search" autocomplete="off" spellcheck="false" placeholder="${c(d("exams.search.ph"))}" aria-label="${c(d("exams.search.ph"))}" />
        </div>
      </div>
      <section class="section" style="padding-bottom:46px;">
        <div class="ebooks-grid" id="exams-grid">${a.map((i,l)=>Jn(i,l)).join("")}</div>
        <div id="exams-no-match" class="qa-empty" style="display:none; padding:30px 10px;"><p>${c(d("exams.noMatch"))}</p></div>
      </section>`;const s=b("#exam-search"),n=M(".exam-card",e),o=b("#exams-no-match");s&&s.addEventListener("input",()=>{const i=J(s.value);let l=0;n.forEach(r=>{const p=!i||(r.dataset.name||"").indexOf(i)!==-1;r.style.display=p?"":"none",p&&l++}),o&&(o.style.display=l?"none":"block")}),H()}function so(e,t,a){const s=G(e,t),n=k(t.title,"en"),o=k(t.title,"as"),i=t.type==="syllabus";return`
      <a class="sub-card reveal exam-sec-card" href="${I()}/${encodeURIComponent(e.id)}/${encodeURIComponent(t.id)}" style="--cat:${s}" data-delay="${a%8*40}">
        <span class="sub-ico">${Nt(t)}</span>
        <span class="exam-sec-txt">
          <b>${c(n)}</b>
          ${o&&o!==n?`<span class="exam-sec-as">${c(o)}</span>`:""}
          ${i?"":`<span class="exam-sec-count" data-count-exam="${c(e.id)}" data-count-section="${c(t.id)}" hidden></span>`}
        </span>
        <span class="exam-sec-arrow" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>
        </span>
      </a>`}function no(e){const t=(e&&e.id||"").toLowerCase(),a=String(k(e&&e.title,"en")||"").toLowerCase(),s=t+" "+a;if(typeof TOPIC_ICON_RULES<"u"){for(const[n,o]of TOPIC_ICON_RULES)if(n.test(s))return o}return xe.default}function as(e,t,a,s,n){const o=G(e,t),i=k(a.title,"en"),l=k(a.title,"as"),r=`${I()}/${encodeURIComponent(e.id)}/${encodeURIComponent(t.id)}/${n?encodeURIComponent(n)+"/":""}${encodeURIComponent(a.id)}`,p=n?`${n}/${a.id}`:a.id;return`
      <a class="sub-card reveal exam-sec-card" href="${r}" style="--cat:${o}" data-delay="${s%8*40}">
        <span class="sub-ico">${no(a)}</span>
        <span class="exam-sec-txt">
          <b>${c(i)}</b>
          ${l&&l!==i?`<span class="exam-sec-as">${c(l)}</span>`:""}
          <span class="exam-sec-count" data-count-exam="${c(e.id)}" data-count-section="${c(t.id)}" data-count-path="${c(p)}" hidden></span>
        </span>
        <span class="exam-sec-arrow" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>
        </span>
      </a>`}function oo(e,t){let a=e||[],s=null;for(const n of t){if(s=a.find(o=>o&&o.id===n)||null,!s)return null;a=s.subcategories||[]}return s}async function _t(e,t,a,s){const n=s&&Array.isArray(s.subcategories)?s.subcategories:[];return n.length?(await Promise.all(n.map(l=>_t(e,t,a.concat(l.id),l)))).reduce((l,r)=>l+r,0):(await API.listExamQuestions(e,t,a[0],a[1])).length}async function Wt(e,t){const a=Array.isArray(t.subcategories)?t.subcategories:[];if(a.length)return(await Promise.all(a.map(o=>_t(e,t.id,[o.id],o)))).reduce((o,i)=>o+i,0);const s=await API.getExamSection(e,t.id);return(s&&s.questions||[]).length}async function Ut(e,t){if(!e||!t)return;const a=Array.from(e.querySelectorAll(".exam-sec-count")),s=u.counts&&u.counts.examSectionCounts;await Promise.all(a.map(async n=>{const o=n.dataset.countExam||t.id,i=n.dataset.countSection,l=(t.sections||[]).find(h=>h.id===i);if(!l||l.type==="syllabus")return;const r=n.dataset.countPath||"";if(s){const h=r?`${o}/${i}/${r}`:`${o}/${i}`;if(Object.prototype.hasOwnProperty.call(s,h)){const m=Number(s[h])||0;m>0&&(n.textContent=`${m} ${d("topic.questions")}`,n.hidden=!1);return}}let p=0;try{if(r){const h=r.split("/").filter(Boolean),m=oo(l.subcategories||[],h);p=await _t(o,i,h,m)}else p=await Wt(o,l)}catch{p=0}p>0&&(n.textContent=`${p} ${d("topic.questions")}`,n.hidden=!1)}))}async function ss(e){if(!e)return 0;const t=u.counts&&u.counts.examSectionCounts;if(t){let n=0,o=!1;if(Object.keys(t).forEach(i=>{const l=i.split("/");if(l[0]!==e.id||l.length!==2)return;const r=(e.sections||[]).find(p=>p.id===l[1]);!r||r.type==="syllabus"||(o=!0,n+=Number(t[i])||0)}),o)return n}const a=(e.sections||[]).filter(n=>n.type!=="syllabus");return(await Promise.all(a.map(n=>Wt(e.id,n).catch(()=>0)))).reduce((n,o)=>n+o,0)}function io(e){const t=a=>(a||[]).reduce((s,n)=>{const o=Array.isArray(n.subcategories)?n.subcategories:[];return s+(o.length?t(o):1)},0);return(e.sections||[]).filter(a=>a.type!=="syllabus").reduce((a,s)=>a+t(s.subcategories),0)}function ns(){return u.lang==="as"?"font-family:var(--font-as, 'Noto Sans Bengali', sans-serif);":""}function X(e,t){return`
              <div><span style="display:block; font-size:.6rem; letter-spacing:.07em; text-transform:uppercase; font-weight:800; color:var(--ink-faint,#94a3b8); margin-bottom:2px;">${c(e)}</span><span style="display:block; font-size:.78rem; font-weight:600; line-height:1.35; color:var(--ink,#0f172a);">${t}</span></div>`}function os(e){const t=e&&e.book;if(!t)return"";const a=u.lang==="as"?"as":"en",s=k(t.authority,a),n=t.authorityUrl?`<a href="${c(t.authorityUrl)}" target="_blank" rel="noopener" style="color:inherit; text-decoration:underline;">${c(s)}</a>`:c(s),o=(e.sections||[]).filter(p=>p.type!=="syllabus").length,i=io(e),l=a==="as"?"":"font-family:var(--font-as, 'Noto Sans Bengali', sans-serif);",r=[X(C("book.publisher"),`<a href="${a==="as"?"/as/about/":"/about/"}" style="color:inherit; text-decoration:underline;">axomexam.in</a>`),X(C("book.code"),c(t.code||"")),X(C("book.edition"),c(C("book.editionValue"))),X(C("book.language"),c(C("book.languageValue"))),X(C("book.conductedBy"),n),X(C("book.subjects"),c(Je("book.subjectsValue",{n:o}))),X(C("book.chapters"),c(Je("book.chaptersValue",{n:i}))),X(C("book.questions"),'<span class="exam-book-qcount">…</span>'),X(C("book.format"),c(C("book.formatValue"))),X(C("book.published"),c(k(t.published,a))),X(C("book.updated"),c(k(t.updated,a)))].join("");return`
          <p style="margin:0 0 10px; font-size:.64rem; letter-spacing:.09em; text-transform:uppercase; font-weight:800; color:var(--ink-faint,#94a3b8);">${c(C("book.title"))} <span style="font-weight:700;${l}">${c(C("book.kicker"))}</span></p>
          <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:12px 18px;">${r}
          </div>`}function is(e){const t=os(e);return t?`
        <div data-axo-book-details="1" style="width:100%; margin-top:14px; padding-top:12px; border-top:1px solid var(--border,#e2e8f0); text-align:left;${ns()}">${t}
        </div>`:""}function rs(){return`
            <p data-axo-book-total="1" style="display:none; align-items:center; gap:7px; margin:12px 0 10px; padding:6px 13px; border-radius:999px; border:1px solid var(--primary,#4f46e5); background:var(--bg-tint,rgba(79,70,229,.08)); color:var(--primary,#4f46e5); font-size:.76rem; font-weight:800; letter-spacing:.01em;"></p>`}async function ro(e,t){const a=e&&e.querySelector("[data-axo-book-total]");if(!a)return;const s=await ss(t).catch(()=>0);s&&(a.textContent=Je("book.totalValue",{n:s.toLocaleString("en-IN")}),a.style.display="inline-flex")}function ls(e){return!e||!e.book?"":`
            <button type="button" class="btn btn-outline btn-sm" data-axo-details-open="1" style="display:none; margin-top:14px;">${c(C("book.moreDetails"))}<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18l6-6-6-6"/></svg></button>`}const lo="@media (max-width:640px){[data-axo-book-details]{display:none !important}[data-axo-details-open]{display:inline-flex !important}}";function co(){if(document.querySelector("style[data-axo-details-style]"))return;const e=document.createElement("style");e.setAttribute("data-axo-details-style","1"),e.textContent=lo,document.head.appendChild(e)}function Qt(){const e=document.querySelector("[data-axo-details-modal]");e&&(e.remove(),document.body.style.overflow="",document.removeEventListener("keydown",cs))}function cs(e){e.key==="Escape"&&Qt()}function po(e){const t=os(e);if(!t)return;Qt();const a=_(e,u.lang),s=document.createElement("div");s.setAttribute("data-axo-details-modal","1"),s.style.cssText="position:fixed; inset:0; z-index:2000; display:flex; align-items:flex-end; justify-content:center; background:rgba(2,6,23,.62);",s.innerHTML=`
        <div role="dialog" aria-modal="true" aria-label="${c(a)}" style="width:100%; max-width:600px; max-height:88vh; overflow:auto; background:var(--bg,#fff); border:1px solid var(--border,#e2e8f0); border-bottom:none; border-radius:18px 18px 0 0; padding:16px 18px 24px; box-shadow:0 -10px 40px rgba(2,6,23,.4); text-align:left;${ns()}">
          <div style="display:flex; align-items:center; gap:12px; margin-bottom:10px;">
            <p style="margin:0; flex:1; font-size:.92rem; font-weight:800; color:var(--ink,#0f172a);">${c(a)}</p>
            <button type="button" class="btn btn-outline btn-sm" data-axo-details-close="1" aria-label="${c(C("book.close"))}" style="flex:0 0 auto; padding:7px 13px;">&times;</button>
          </div>${t}
        </div>`,document.body.appendChild(s),document.body.style.overflow="hidden",document.addEventListener("keydown",cs),s.addEventListener("click",o=>{(o.target===s||o.target.closest("[data-axo-details-close]"))&&Qt()}),ds(s,e);const n=s.querySelector("[data-axo-details-close]");n&&n.focus()}async function ds(e,t){const a=e&&e.querySelector(".exam-book-qcount");if(!a)return;const s=await ss(t).catch(()=>0);a.textContent=s>0?Je("book.questionsValue",{n:s.toLocaleString("en-IN")}):C("book.formatValue")}function Be(){const e=b("#stat-total-questions");if(e){const s=u.questionsTotal||u.topicIndex.reduce((n,o)=>n+(o.nQuestions||0),0)+(u.examQuestionTotal||0)+(u.caQuestionTotal||0)+(u.mockTotal||0);e.textContent=`${s.toLocaleString()}+`}const t=b("#stat-total-pdfs");t&&(t.textContent=`${u.pdfsTotal||pa}+`);const a=b("#stat-total-topics");if(a){const s=u.topicsTotal||u.topicIndex.length;a.textContent=`${s.toLocaleString()}+`}Yt()}function Yt(){const e=document.getElementById("axo-banner");if(!e)return;const t=e.querySelectorAll(".axo-banner-stats b");if(!t.length)return;const a=document.getElementById("stat-total-questions"),s=document.getElementById("stat-total-topics");let n=a&&a.textContent.trim(),o=s&&s.textContent.trim();if(!n){const r=u.questionsTotal||u.topicIndex.reduce((p,h)=>p+(h.nQuestions||0),0)+(u.examQuestionTotal||0)+(u.caQuestionTotal||0)+(u.mockTotal||0);if(!r)return;n=`${r.toLocaleString()}+`}o||(o=`${(u.topicsTotal||u.topicIndex.length).toLocaleString()}+`);const i=t[0].textContent,l=t[1]?t[1].textContent:"";i===n&&l===o||(t[0].textContent=n,t[1]&&(t[1].textContent=o),e.querySelectorAll(".axo-banner-as, .axo-banner-en").forEach(r=>{let p=r.innerHTML;i&&i!==n&&(p=p.split(i).join(n)),l&&l!==o&&(p=p.split(l).join(o)),r.innerHTML=p}))}function uo(){document.getElementById("axo-banner")&&Yt();const e=document.getElementById("app");!e||!window.MutationObserver||new MutationObserver(()=>Yt()).observe(e,{childList:!0,subtree:!0})}function mo(){return u.counts&&typeof u.counts.examsTotal=="number"?(u.examQuestionTotal=u.counts.examsTotal,u.examTotalLoaded=!0,Be(),Promise.resolve(u.examQuestionTotal)):(u.examTotalPromise||(u.examTotalPromise=(async()=>{try{await de();const e=(u.exams||[]).filter(a=>ht(a));let t=0;for(const a of e){const s=Array.isArray(a.sections)?a.sections:[],n=await Promise.all(s.map(o=>!o||o.type==="syllabus"?Promise.resolve(0):Wt(a.id,o).catch(()=>0)));t+=n.reduce((o,i)=>o+i,0),u.examQuestionTotal=t,Be()}u.examQuestionTotal=t,u.examTotalLoaded=!0}catch{}return Be(),u.examQuestionTotal})()),u.examTotalPromise)}function ps(){const e=u.caCounts||{};M(".exam-sec-count[data-ca-count]").forEach(t=>{const a=t.dataset.caCount;if(!a||!Object.prototype.hasOwnProperty.call(e,a))return;const s=Number(e[a])||0;s>0&&(t.textContent=`${s} ${d("topic.questions")}`,t.hidden=!1)})}function us(){return u.caTotalPromise||(u.caTotalPromise=(async()=>{try{const e=await API.getCurrentAffairsCounts();u.caCounts=e&&e.counts||{},u.caQuestionTotal=e&&e.total||0,Be(),ps()}catch{}return u.caQuestionTotal})()),u.caTotalPromise}async function ho(e,t){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`,await de();const a=pe(t);if(!a){e.innerHTML=`
        <div class="page-head" style="text-align:center; max-width:720px; margin:0 auto; padding:40px 16px; box-sizing:border-box;">
          <h1>${d("exams.title")}</h1>
          <p class="page-desc" style="margin:12px auto 0 auto; text-align:center;">${c(d("exams.noExam"))}</p>
          <div style="margin-top:20px;"><a class="btn btn-accent" href="${I()}">${d("exams.backToExams")}</a></div>
        </div>`;return}const s=G(a),n=_(a,"en"),o=_(a,"as"),i=k(a.subtitle,"en"),l=k(a.subtitle,"as");if(!ye(a)){e.innerHTML=bt(a);return}const p=a.sections||[],h=a.cover?String(a.cover):"",m=`${c(n)}${o&&o!==n?` <span class="exam-head-as">${c(o)}</span>`:""}`,f=`${c(i)}${l&&l!==i?` &bull; ${c(l)}`:""}`,v=`
          <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${I()}">${d("nav.exams")}</a><span class="bc-sep">/</span>
          <span>${c(n)}</span>`,g=h?`<div class="page-head">
          <nav class="breadcrumb">${v}</nav>
        </div>
        <section class="exam-cover-hero" style="--ebk:${s}">
          <div class="exam-cover-hero-media">
            <img src="${c(h)}" alt="${c(Gt(a,u.lang))}" width="912" height="1166" loading="eager" decoding="async" style="max-height:320px; width:auto; max-width:100%;">
          </div>
          <div class="exam-cover-hero-info">
            <h1>${m}</h1>
            <p class="page-desc">${f}</p>${rs()}${ls(a)}${is(a)}
          </div>
        </section>`:`<div class="page-head">
          <nav class="breadcrumb">${v}</nav>
          <h1>${m}</h1>
          <p class="page-desc">${f}</p>${rs()}${ls(a)}${is(a)}
        </div>`;e.innerHTML=`
      ${g}
      <section class="section" style="padding-bottom:46px;">
        <div class="sub-grid exam-sec-grid" style="--cat:${s}">
          ${p.map((w,$)=>so(a,w,$)).join("")}
        </div>
      </section>`,H(),Ut(e,a),ds(e,a),ro(e,a),co();const y=e.querySelector("[data-axo-details-open]");y&&y.addEventListener("click",()=>po(a)),ft(a)&&gt(a)}function ms(e,t){const a=K(e,t);return a.length?`
      <div class="qa-options" style="display:flex; flex-direction:column; gap:8px; margin:0 0 12px 0; padding:0; text-align:left;">
        ${a.map((s,n)=>`
          <div style="font-size:0.88rem; color:var(--ink-soft,#334155); background:var(--bg-subtle,#f8fafc); padding:8px 12px; border-radius:8px; border:1px solid var(--border,#e2e8f0); display:flex; align-items:flex-start; gap:6px; text-align:left;">
            <b style="color:var(--primary,#2563eb); flex-shrink:0;">(${String.fromCharCode(65+n)})</b>
            <span style="flex:1; line-height:1.4;">${L(s)}</span>
          </div>
        `).join("")}
      </div>`:""}function fo(e,t,a){const s=String(a||"").replace(/<[^>]+>/g,"").trim();if(s){const o=/^[\(\[]?([a-eA-E])[\)\]]?[.)]?$/.exec(s);if(!o)return a;const i=K(e,t),l=o[1].toLowerCase().charCodeAt(0)-97;return i[l]===void 0||i[l]===""?a:`${o[1].toUpperCase()}) ${i[l]}`}const n=Le(e);if(n&&n.length){const o=e&&e.correct!==void 0?e.correct:e?e.answer:void 0;if(Number.isInteger(o)){if(o>=0&&o<n.length)return n[o].letter||String.fromCharCode(65+o)}else if(typeof o=="string"){const i=/^[\(\[]?([a-eA-E])[\)\]]?[.)]?$/.exec(o.trim());if(i)return i[1].toUpperCase()}}return a}function hs(e,t,a,s){const n=s?"":k(e.category,a),o=B(e,"question",a),i=fo(e,a,B(e,"answer",a)),l=B(e,"explanation",a),r=Te(e),p=Le(e),h=e.a&&typeof e.a=="object"&&e.a[a]||e.a||e.answer,m=Array.isArray(h)||i.includes("qa-step-line"),f=n?`<span style="display:block; margin-bottom:4px; font-size:.68rem; font-weight:800; letter-spacing:.4px; text-transform:uppercase; color:var(--ebk,#4f46e5);">${c(n)}</span>`:"";return m?`
        <article class="qa-card" data-n="${t}" style="box-sizing:border-box; width:100%; background:var(--card-bg,#fff); border:1px solid var(--border,#e2e8f0); border-radius:12px; padding:18px 20px; margin-bottom:0; box-shadow:0 2px 6px rgba(0,0,0,0.03); text-align:left;">
          <div class="qa-q" style="margin:0 0 10px 0; padding:0; font-size:1rem; font-weight:700; color:var(--ink,#0f172a); line-height:1.5; text-align:left;">
            ${f}${t}. ${L(o)}
          </div>
          ${r}
          ${p?$e(e,{compact:!0}):ms(e,a)}
          <div class="qa-solution" style="border-top:1px dashed var(--border,#e2e8f0); padding-top:10px; margin:0; font-size:0.9rem; line-height:1.6; color:var(--ink-soft,#334155); text-align:left;">
            <div class="a-body" style="margin:0; padding:0; text-align:left;">${i}</div>
            ${l?`
              <div class="qa-exp" style="margin-top:8px; padding:0; font-size:0.86rem; color:var(--ink-muted,#64748b); text-align:left;">
                <b style="color:var(--ink,#0f172a);">${a==="as"?"ব্যাখ্যা":"Explanation"}:</b> ${l}
              </div>`:""}
          </div>
        </article>`:`
      <article class="qa-card" data-n="${t}" style="box-sizing:border-box; width:100%; background:var(--card-bg,#fff); border:1px solid var(--border,#e2e8f0); border-radius:14px; padding:18px 20px; margin-bottom:0; box-shadow:0 2px 6px rgba(0,0,0,0.03); text-align:left;">
        <div class="qa-q" style="display:flex; align-items:flex-start; gap:10px; margin:0 0 12px 0; padding:0; text-align:left;">
          <span class="qno" style="flex-shrink:0; width:28px; height:28px; border-radius:8px; background:var(--primary-soft,#eff6ff); color:var(--primary,#2563eb); font-weight:800; font-size:0.88rem; display:inline-flex; align-items:center; justify-content:center; line-height:1; box-sizing:border-box; margin-top:1px;">${t}</span>
          <span class="qtext" style="flex:1; font-weight:500; font-size:0.96rem; color:var(--ink,#0f172a); line-height:1.55; text-align:left; margin:0; padding:0;">${f}${L(o)}</span>
        </div>
        ${r}
        ${p?$e(e):ms(e,a)}
        ${i?`<div class="qa-a" style="margin:10px 0 0 0; padding:0; display:flex; align-items:flex-start; gap:6px; text-align:left;">
          <span class="a-label" style="font-weight:700; color:var(--primary,#2563eb); flex-shrink:0; font-size:0.92rem;">${d("topic.answer")}:</span>
          <span class="a-body" style="font-weight:600; color:var(--ink,#0f172a); line-height:1.45; font-size:0.92rem; text-align:left;">${L(i)}</span>
        </div>`:""}
        ${l?`
          <div class="qa-exp" style="margin-top:8px; padding:0; font-size:0.86rem; color:var(--ink-muted,#64748b); line-height:1.45; text-align:left;">
            <b style="color:var(--ink,#0f172a);">${a==="as"?"ব্যাখ্যা":"Explanation"}:</b> ${L(l)}
          </div>`:""}
      </article>`}function fs(e,t,a){const s=Array.isArray(e)?e:[],n=Number.isInteger(t)?t:0;return`<div class="qa-list">${s.map((o,i)=>["en","as"].map(l=>`<div data-axo-lang="${l}">${hs(o,n+i+1,l,!!a)}</div>`).join("")).join("")}</div>`}const Vt={};async function gs(e,t,a){if(!t||!pe(e)?.hasNotes)return"";Vt[e]||(Vt[e]=await API.getExamNotes(e));const n=(Vt[e]||{})[t];if(!n)return"";const o=(n[a]&&n[a].length?n[a]:n.en)||[];if(!o.length)return"";const i=r=>c(String(r??"")),l=o.map(r=>{const p=r[0],h=r[1];return p==="h3"?`<h3 class="ebk-note-h">${i(h)}</h3>`:p==="p"?`<p class="ebk-note-p">${i(h)}</p>`:p==="tip"?`<div class="ebk-note-tip"><strong>${a==="as"?"পৰীক্ষাৰ টিপ":"Exam tip"}:</strong> ${i(h)}</div>`:p==="ul"?`<ul class="ebk-note-ul">${(h||[]).map(m=>`<li>${i(m)}</li>`).join("")}</ul>`:""}).join("");return`
      <section class="ebk-notes" id="study-notes">
        <h2 class="ebk-notes-title">${a==="as"?"অধ্যয়ন টোকা":"Study notes"}</h2>
        <p class="ebk-notes-lead">${a==="as"?"প্ৰশ্নবোৰত হাত দিয়াৰ আগতে এইখিনি পঢ়ি লওক। তলৰ প্ৰতিটো কথা DHS আৰু DME কাৰিকৰী গ্ৰেড III পৰীক্ষাৰ বাবে লিখা।":"Read this before you attempt the questions. It is written for the DHS &amp; DME Technical Grade III paper."}</p>
        ${l}
      </section>`}function Kt(e,t,a){const s=Array.isArray(t)?t:[];return()=>{if(e){if(!s.length){e.innerHTML=a||`<div class="qa-empty"><p>${c(d("exams.noContent"))}</p></div>`;return}e.innerHTML=fs(s,0,!1)}}}function go(e,t,a,s){const n=e.type||t&&t.type||"qa",o=String(s||"exam-ch").replace(/[^A-Za-z0-9_-]/g,"");if(n==="syllabus"||e.chapters&&e.chapters.length){const l=e.chapters||[];return l.length?`<div class="ebk-chapters">${l.map((r,p)=>`
        <section class="ebk-chapter" id="${o}-${p}">
          <h3 class="ebk-ch-title"><span class="ebk-ch-no">${p+1}</span>${c(k(r.title,a))}</h3>
          <div class="ebk-ch-body">${Ua(k(r.content,a))}</div>
        </section>`).join("")}</div>`:`<div class="qa-empty"><p>${c(d("exams.noContent"))}</p></div>`}const i=Array.isArray(e.questions)?e.questions:[];return i.length?`<div class="qa-list">${i.map((l,r)=>hs(l,r+1,a)).join("")}</div>`:`<div class="qa-empty"><p>${c(d("exams.noContent"))}</p></div>`}function bo(e,t){return["en","as"].map(a=>`<div data-axo-lang="${a}">${go(e,t,a,a==="en"?"exam-ch":"exam-ch-as")}</div>`).join("")}async function vo(e,t,a){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`,await de();const s=pe(t),n=s?(s.sections||[]).find(T=>T.id===a):null;if(s&&!ye(s)){e.innerHTML=bt(s);return}if(ft(s)&&gt(s),!s||!n){e.innerHTML=`
        <div class="page-head" style="text-align:center; max-width:720px; margin:0 auto; padding:40px 16px; box-sizing:border-box;">
          <h1>${d("exams.title")}</h1>
          <p class="page-desc" style="margin:12px auto 0 auto; text-align:center;">${c(d("exams.noExam"))}</p>
          <div style="margin-top:20px;"><a class="btn btn-accent" href="${I()}">${d("exams.backToExams")}</a></div>
        </div>`;return}const o=Array.isArray(n.subcategories)?n.subcategories:[];if(o.length){const T=G(s,n),S=_(s,"en"),P=k(n.title,"en"),j=k(n.title,"as");e.innerHTML=`
        <div class="page-head">
          <nav class="breadcrumb">
            <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
            <a href="${I()}">${d("nav.exams")}</a><span class="bc-sep">/</span>
            <a href="${I()}/${encodeURIComponent(t)}">${c(S)}</a><span class="bc-sep">/</span>
            <span>${c(P)}</span>
          </nav>
          <h1>${c(P)}${j&&j!==P?` <span class="exam-head-as">${c(j)}</span>`:""}</h1>
          <p class="exams-choose">${d("exams.subCategories")}</p>
        </div>
        <section class="section" style="padding-bottom:46px;">
          <div class="sub-grid exam-sec-grid" style="--cat:${T}">
            ${o.map((z,R)=>as(s,n,z,R)).join("")}
          </div>
        </section>`,H(),Ut(e,s);return}let i=null;try{i=await API.getExamSection(t,a)}catch{i=null}const l=G(s,n),r=_(s,"en"),p=k(n.title,"en");if(!i){e.innerHTML=`
        <div class="page-head">
          <nav class="breadcrumb">
            <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
            <a href="${I()}">${d("nav.exams")}</a><span class="bc-sep">/</span>
            <a href="${I()}/${encodeURIComponent(t)}">${c(r)}</a><span class="bc-sep">/</span>
            <span>${c(p)}</span>
          </nav>
          <h1>${c(p)}</h1>
        </div>
        <div class="qa-empty"><div class="big">
          <svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4h6a4 4 0 0 1 4 4v12a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v12a3 3 0 0 1 3-3h7z"/></svg>
        </div><p>${c(d("exams.noContent"))}</p>
        <div style="margin-top:16px;"><a class="btn btn-outline btn-sm" href="${I()}/${encodeURIComponent(t)}">${d("exams.backToExams")}</a></div></div>`;return}const h=u.lang==="as"?"as":"en",m=k(i.title,"en")||p,f=k(i.title,"as")||k(n.title,"as"),v=x(i.description),g=(i.type||n.type)==="syllabus";e.innerHTML=`
      <div class="page-head ebk-page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${I()}">${d("nav.exams")}</a><span class="bc-sep">/</span>
          <a href="${I()}/${encodeURIComponent(t)}">${c(r)}</a><span class="bc-sep">/</span>
          <span>${c(m)}</span>
        </nav>
      </div>
      <div class="ebk-reader" style="--ebk:${l};">
        <header class="ebk-head-card ebk-head-clean">
          <div class="ebk-head-info">
            <div class="ebk-chips">
              <span class="ebk-chip ebk-chip-solid">${c(r)}</span>
              <span class="ebk-chip">${c(d(g?"exams.syllabus":"exams.questions"))}</span>
            </div>
            <h2 class="ebk-head-title">${c(m)}${f&&f!==m?`<span class="ebk-head-title-as">${c(f)}</span>`:""}</h2>
            ${v?`<p class="ebk-desc">${c(v).replace(/\n/g,"<br>")}</p>`:""}
          </div>
        </header>

        <div class="ebk-read-toolbar">
          <div class="lang-switch ebk-tswitch" role="group" aria-label="Reading language">
            <button type="button" class="lang-btn ${h==="as"?"active":""}" data-exlang="as">${d("topic.lang.as")}</button>
            <button type="button" class="lang-btn ${h==="en"?"active":""}" data-exlang="en">${d("topic.lang.en")}</button>
          </div>
        </div>

        <div id="exam-body"></div>

        <div class="ebk-reader-foot">
          <a class="btn btn-outline btn-sm" href="${I()}/${encodeURIComponent(t)}">
            <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>
            ${d("exams.backToExams")}
          </a>
        </div>
      </div>`;const y=b("#exam-body");((i.type||n&&n.type)==="syllabus"||i.chapters&&i.chapters.length?()=>{y&&(y.innerHTML=bo(i,n))}:Kt(y,Array.isArray(i.questions)?i.questions:[],`<div class="qa-empty"><p>${c(d("exams.noContent"))}</p></div>`))(),ve(l),M(".lang-btn",e).forEach(T=>{T.addEventListener("click",()=>{const S=T.dataset.exlang;u.lang=S,document.body.setAttribute("data-lang",S),Array.from(e.querySelectorAll(".lang-btn")).forEach(P=>P.classList.toggle("active",P.dataset.exlang===S)),ae()})})}async function xo(e,t,a,s){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`,await de();const n=pe(t),o=n?(n.sections||[]).find(P=>P.id===a):null,i=o?(o.subcategories||[]).find(P=>P.id===s):null;if(n&&!ye(n)){e.innerHTML=bt(n);return}if(ft(n)&&gt(n),!n||!o||!i){e.innerHTML=`
        <div class="page-head" style="text-align:center; max-width:720px; margin:0 auto; padding:40px 16px; box-sizing:border-box;">
          <h1>${d("exams.title")}</h1>
          <p class="page-desc" style="margin:12px auto 0 auto; text-align:center;">${c(d("exams.noExam"))}</p>
          <div style="margin-top:20px;"><a class="btn btn-accent" href="${I()}">${d("exams.backToExams")}</a></div>
        </div>`;return}const l=Array.isArray(i.subcategories)?i.subcategories:[];if(l.length){const P=G(n,o),j=_(n,"en"),z=k(o.title,"en"),R=k(i.title,"en"),N=k(i.title,"as"),Q=`${I()}/${encodeURIComponent(t)}/${encodeURIComponent(a)}`;e.innerHTML=`
        <div class="page-head">
          <nav class="breadcrumb">
            <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
            <a href="${I()}">${d("nav.exams")}</a><span class="bc-sep">/</span>
            <a href="${I()}/${encodeURIComponent(t)}">${c(j)}</a><span class="bc-sep">/</span>
            <a href="${Q}">${c(z)}</a><span class="bc-sep">/</span>
            <span>${c(R)}</span>
          </nav>
          <h1>${c(R)}${N&&N!==R?` <span class="exam-head-as">${c(N)}</span>`:""}</h1>
          <p class="exams-choose">${d("exams.subCategories")}</p>
        </div>
        <section class="section" style="padding-bottom:46px;">
          <div class="sub-grid exam-sec-grid" style="--cat:${P}">
            ${l.map((we,ne)=>as(n,o,we,ne,i.id)).join("")}
          </div>
        </section>`,H(),Ut(e,n);return}const r=G(n,o),p=_(n,"en"),h=k(o.title,"en"),m=k(i.title,"en"),f=k(i.title,"as"),v=`${I()}/${encodeURIComponent(t)}/${encodeURIComponent(a)}`;let g=[];try{g=await API.listExamQuestions(t,a,s)}catch{return ut(e)}Array.isArray(g)||(g=[]);const y=u.lang==="as"?"as":"en",w=g.length,$=await gs(t,s,y);e.innerHTML=`
      <div class="page-head ebk-page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${I()}">${d("nav.exams")}</a><span class="bc-sep">/</span>
          <a href="${I()}/${encodeURIComponent(t)}">${c(p)}</a><span class="bc-sep">/</span>
          <a href="${v}">${c(h)}</a><span class="bc-sep">/</span>
          <span>${c(m)}</span>
        </nav>
      </div>
      <div class="ebk-reader" style="--ebk:${r};">
        <header class="ebk-head-card ebk-head-clean">
          <div class="ebk-head-info">
            <div class="ebk-chips">
              <span class="ebk-chip ebk-chip-solid">${c(p)}</span>
              <span class="ebk-chip">${c(d("exams.practice"))}</span>
            </div>
            <h2 class="ebk-head-title">${c(m)}${f&&f!==m?`<span class="ebk-head-title-as">${c(f)}</span>`:""}</h2>
            ${w?`<p class="ebk-desc">${w} ${c(d("exams.questionCount"))}</p>`:""}
          </div>
        </header>

        <div class="ebk-read-toolbar">
          <div class="lang-switch ebk-tswitch" role="group" aria-label="Reading language">
            <button type="button" class="lang-btn ${y==="as"?"active":""}" data-exlang="as">${d("topic.lang.as")}</button>
            <button type="button" class="lang-btn ${y==="en"?"active":""}" data-exlang="en">${d("topic.lang.en")}</button>
          </div>
        </div>

        <div id="exam-body"></div>
        ${$}

        <div class="ebk-reader-foot">
          <a class="btn btn-outline btn-sm" href="${v}">
            <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>
            ${d("exams.backToSection")}
          </a>
        </div>
      </div>`;const A=b("#exam-body"),T=!g.length&&await API.isExamTopicPreparing(t,a,s);Kt(A,g,T?Za():`<div class="qa-empty"><p>${c(d("exams.noContent"))}</p></div>`)(),ve(r),M(".lang-btn",e).forEach(P=>{P.addEventListener("click",()=>{const j=P.dataset.exlang;u.lang=j,document.body.setAttribute("data-lang",j),Array.from(e.querySelectorAll(".lang-btn")).forEach(z=>z.classList.toggle("active",z.dataset.exlang===j)),ae()})})}async function yo(e,t,a,s,n){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`,await de();const o=pe(t),i=o?(o.sections||[]).find(R=>R.id===a):null,l=i?(i.subcategories||[]).find(R=>R.id===s):null,r=l?(l.subcategories||[]).find(R=>R.id===n):null;if(o&&!ye(o)){e.innerHTML=bt(o);return}if(ft(o)&&gt(o),!o||!i||!l||!r){e.innerHTML=`
        <div class="page-head" style="text-align:center; max-width:720px; margin:0 auto; padding:40px 16px; box-sizing:border-box;">
          <h1>${d("exams.title")}</h1>
          <p class="page-desc" style="margin:12px auto 0 auto; text-align:center;">${c(d("exams.noExam"))}</p>
          <div style="margin-top:20px;"><a class="btn btn-accent" href="${I()}">${d("exams.backToExams")}</a></div>
        </div>`;return}const p=G(o,i),h=_(o,"en"),m=k(i.title,"en"),f=k(l.title,"en"),v=k(r.title,"en"),g=k(r.title,"as"),y=`${I()}/${encodeURIComponent(t)}/${encodeURIComponent(a)}`,w=`${y}/${encodeURIComponent(s)}`;let $=[];try{$=await API.listExamQuestions(t,a,s,n)}catch{return ut(e)}Array.isArray($)||($=[]);const A=u.lang==="as"?"as":"en",T=$.length,S=await gs(t,n,A);e.innerHTML=`
      <div class="page-head ebk-page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${I()}">${d("nav.exams")}</a><span class="bc-sep">/</span>
          <a href="${I()}/${encodeURIComponent(t)}">${c(h)}</a><span class="bc-sep">/</span>
          <a href="${y}">${c(m)}</a><span class="bc-sep">/</span>
          <a href="${w}">${c(f)}</a><span class="bc-sep">/</span>
          <span>${c(v)}</span>
        </nav>
      </div>
      <div class="ebk-reader" style="--ebk:${p};">
        <header class="ebk-head-card ebk-head-clean">
          <div class="ebk-head-info">
            <div class="ebk-chips">
              <span class="ebk-chip ebk-chip-solid">${c(h)}</span>
              <span class="ebk-chip">${c(d("exams.practice"))}</span>
            </div>
            <h2 class="ebk-head-title">${c(v)}${g&&g!==v?`<span class="ebk-head-title-as">${c(g)}</span>`:""}</h2>
            ${T?`<p class="ebk-desc">${T} ${c(d("exams.questionCount"))}</p>`:""}
          </div>
        </header>

        <div class="ebk-read-toolbar">
          <div class="lang-switch ebk-tswitch" role="group" aria-label="Reading language">
            <button type="button" class="lang-btn ${A==="as"?"active":""}" data-exlang="as">${d("topic.lang.as")}</button>
            <button type="button" class="lang-btn ${A==="en"?"active":""}" data-exlang="en">${d("topic.lang.en")}</button>
          </div>
        </div>

        <div id="exam-body"></div>
        ${S}

        <div class="ebk-reader-foot">
          <a class="btn btn-outline btn-sm" href="${w}">
            <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>
            ${c(d("exams.backToSection"))}
          </a>
        </div>
      </div>`;const P=b("#exam-body"),j=!$.length&&await API.isExamTopicPreparing(t,a,s,n);Kt(P,$,j?Za():`<div class="qa-empty"><p>${c(d("exams.noContent"))}</p></div>`)(),ve(p),M(".lang-btn",e).forEach(R=>{R.addEventListener("click",()=>{const N=R.dataset.exlang;u.lang=N,document.body.setAttribute("data-lang",N),Array.from(e.querySelectorAll(".lang-btn")).forEach(Q=>Q.classList.toggle("active",Q.dataset.exlang===N)),ae()})})}function xt(e,t){const a=String(e??""),s=a.length<=2?"":a.length===3?" is-3":a.length===4?" is-4":" is-5",n=`<span class="sub-ico-txt">${c(a)}</span>`;if(!t)return`<span class="sub-ico${s}">${n}</span>`;const o=c(String(t));return`<span class="sub-ico${s} has-logo">${n}<img src="${o}" alt="" loading="lazy" decoding="async" onerror="var b=this.parentNode;this.remove();b.classList.remove('has-logo');"></span>`}function Z(){return u.lang==="as"?"/as/previous-year":"/previous-year"}async function wo(e,t){const a=document.querySelector(".desktop-lang-toggle a[hreflang]");if(a&&(a.href=dt(ot())),e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("load.loading")}</p></div>`,t.length===1)return $o(e);const s=(typeof CONFIG<"u"&&CONFIG.PYEAR_EXAMS||[]).find(r=>r.id===t[1]);if(!s)return U(e);const n=Array.isArray(s.children)?s.children:[];if(n.length>0){if(t.length===2)return ko(e,s,n);const r=n.find(m=>m.id===t[2]);if(!r)return U(e);if(t.length===3){const m=await API.listPreviousYearYears(s.id,r.id);return bs(e,r,m,s)}const p=t[3],h=await API.listPreviousYearPdfs(s.id,p,r.id);return vs(e,r,p,h,s)}if(t.length===2){const r=await API.listPreviousYearYears(s.id);return bs(e,s,r)}const i=t[2],l=await API.listPreviousYearPdfs(s.id,i);vs(e,s,i,l)}function ko(e,t,a){const s=q(),n=t.id==="railway"?`
      <a class="sub-card reveal" data-axo-full-load href="${Z()}/railway/2023/" style="--cat:#0ea5e9">
        ${xt("PDF")}
        <span style="display:flex;flex-direction:column;gap:2px;text-align:left">
          <strong>${s?"ৰে’লৱে ২০২৩ৰ আৰ্হিত অনুশীলনী প্ৰশ্নকাকত":"Railway 2023 Pattern Practice Paper"}</strong>
          <span>${s?"১০০টা প্ৰশ্ন · ৯০ মিনিট · উত্তৰসহ PDF":"100 questions · 90 minutes · PDF with answers"}</span>
        </span>
      </a>`:"";e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${u.lang==="as"?"/as/":"/"}">${C("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${Z()}">${C("page.previous-year.title")}</a><span class="bc-sep">/</span>
          <span>${c(x(t.name))}</span>
        </nav>
        <h1>${c(x(t.name))} ${C("pyear.titleSuffix")}</h1>
        <p class="page-desc">${C("pyear.chooseSection.sub")}</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        <div class="section-head"><div><h2>${C("pyear.chooseSection")}</h2></div></div>
        <div class="sub-grid">
          ${a.map((o,i)=>`
            <a class="sub-card reveal" href="${Z()}/${t.id}/${o.id}" style="--cat:${o.color||t.color}" data-delay="${i*40}">
              ${xt(o.icon||o.id.slice(0,2).toUpperCase(),o.logo)}
              <span style="display:flex; flex-direction:column; gap:2px; text-align:left;">
                <span style="font-weight:600; font-size:0.94rem; color:var(--ink,#0f172a);">${c(x(o.collection||o.name))}</span>
                <span style="font-size:0.75rem; color:var(--ink-soft,#64748b);">${o.sets?c(Object.keys(o.sets).join(" · ")):C("pyear.years")}</span>
              </span>
            </a>`).join("")}
          ${n}
        </div>
      </section>`,H(),!t.paperGuide&&V(e,{id:t.id,name:x(t.name)+" Previous Year Papers",count:a.length,h2:x(t.name)+" Previous Year Question Papers",items:a.map(o=>({name:x(o.collection||o.name),count:0}))})}function $o(e){const t=typeof CONFIG<"u"&&CONFIG.PYEAR_EXAMS||[];e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb"><a href="${u.lang==="as"?"/as/":"/"}">${C("breadcrumb.home")}</a><span class="bc-sep">/</span><span>${C("page.previous-year.title")}</span></nav>
        <h1>${C("page.previous-year.title")}</h1>
        <p class="page-desc">${C("page.previous-year.sub")}</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        ${t.length?`
          <div class="section-head"><div><h2>${C("pyear.choose")}</h2><p class="sec-sub">${C("pyear.choose.sub")}</p></div></div>
          <div class="sub-grid">
            ${t.map((a,s)=>`
              <a class="sub-card reveal" href="${Z()}/${a.id}" style="--cat:${a.color}" data-delay="${s*40}">
                ${xt(a.icon||a.id.slice(0,2).toUpperCase(),a.logo)}
                <span style="display:flex; flex-direction:column; gap:2px; text-align:left;">
                  <span style="font-weight:600; font-size:0.94rem; color:var(--ink,#0f172a);">${c(x(a.name))}</span>
                  <span style="font-size:0.75rem; color:var(--ink-soft,#64748b);">${C("pyear.years")}</span>
                </span>
              </a>`).join("")}
          </div>`:`<div class="info-panel"><p>${d("downloads.none")}</p></div>`}
      </section>`,H(),V(e,{name:"Previous Year Question Papers",noDefaults:!0,h2:"Previous Year Question Papers for Assam and Central Exams",info:"Solving previous year papers is the fastest way to understand the real difficulty of an examination. Choose an exam to find question booklets by post and year for Assam Police, DHS and DME, ADRE, Guwahati High Court, Railway and SSC recruitment. Use them to identify repeated topics, judge the weight of each section and plan your revision with evidence rather than guesswork.",items:t.map(a=>({name:x(a.name),count:0})),tips:["Attempt the paper once under a timer without looking at any notes.","Compare your answers with the official key and list every repeated topic.","Shortlist the two or three sections where you lost the most marks.","Reattempt the same paper after two weeks to confirm real improvement."],faqs:[{q:"Are these the original previous year question papers?",a:"Check the label for the exam, post and year. The DHS and DME Grade III files are question booklets. The DHS Grade IV files are practice papers."},{q:"Can I download the papers for offline practice?",a:"Yes. Every paper can be downloaded as a PDF and used on a mobile or printed copy for offline practice."},{q:"Do previous year papers repeat in the actual exam?",a:"Exact questions rarely repeat, but the topics, difficulty level and question style repeat often. That is why solving them is so useful."}]})}function bs(e,t,a,s){const n=s?`<a href="${Z()}/${s.id}">${c(x(s.name))}</a><span class="bc-sep">/</span>`:"";if(e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${u.lang==="as"?"/as/":"/"}">${C("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${Z()}">${C("page.previous-year.title")}</a><span class="bc-sep">/</span>
          ${n}
          <span>${c(x(t.name))}</span>
        </nav>
        <h1>${c(x(t.collection)||x(t.name)+" "+C("pyear.titleSuffix"))}</h1>
        <p class="page-desc">${C("pyear.chooseYear")}</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        ${a.length?`
          <div class="sub-grid">
            ${a.map((i,l)=>`
              <a class="sub-card reveal" href="${Z()}/${s?s.id+"/":""}${t.id}/${i}" style="--cat:${t.color}" data-delay="${l*50}">
                ${xt(i,t.logo)}
                <span style="display:flex; flex-direction:column; gap:2px; text-align:left;">
                  <span style="font-weight:600; font-size:0.94rem; color:var(--ink,#0f172a);">${c(i)}</span>
                  <span style="font-size:0.75rem; color:var(--ink-soft,#64748b);">${c(t.sets?x(t.collection||t.name):C("pyear.papers"))}</span>
                </span>
              </a>`).join("")}
          </div>`:`<div class="info-panel"><p>${C("pyear.noYears")}</p></div>`}
      </section>`,H(),s?.paperGuide)return;const o=u.lang==="as";V(e,{id:t.id,name:o?`${x(t.name)} বিগত বছৰৰ প্ৰশ্নকাকত`:`${x(t.name)} previous year question papers`,count:a.length,h2:o?`${x(t.name)} — বছৰ অনুসৰি বিগত বছৰৰ প্ৰশ্নকাকত`:`${x(t.name)} Previous Year Question Papers by Year`,items:a.map(i=>({name:String(i),count:0}))})}function vs(e,t,a,s,n){const o=t.sets?.[a],i=o?x(t.name)+" "+a:"",l=t.practice?{en:"Practice Paper · Set ",as:"অনুশীলনী প্ৰশ্নকাকত · ছেট "}:{en:"Question Paper · Set ",as:"প্ৰশ্নকাকত · ছেট "},r=o?x(l)+o:x(t.name)+" • "+a,p=n?`${Z()}/${n.id}/${t.id}`:`${Z()}/${t.id}`,h=n?`<a href="${Z()}/${n.id}">${c(x(n.name))}</a><span class="bc-sep">/</span>`:"",m=g=>`
      <div class="dl-item">
        <span class="dl-ico dl-ico--pdf"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M8.5 13h7"/><path d="M8.5 17h4.5"/></svg></span>
        <span class="dl-meta"><b>${c(i||g.name.replace(/\.pdf$/i,"").replace(/[-_]+/g," "))}</b><span>${c(r)}</span></span>
        <a class="dl-btn dl-save" href="${g.url}" download target="_blank" rel="noopener" style="text-transform:none;">${C("dl.download")}</a>
      </div>`;if(e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${u.lang==="as"?"/as/":"/"}">${C("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${Z()}">${C("page.previous-year.title")}</a><span class="bc-sep">/</span>
          ${h}
          <a href="${p}">${c(x(t.name))}</a><span class="bc-sep">/</span>
          <span>${c(a)}</span>
        </nav>
        <h1>${c(x(t.name))} — ${c(a)}</h1>
        <p class="page-desc">${i?C("btn.download"):d("page.downloads.sub")}</p>
      </div>
      <section class="section" style="padding-bottom:44px;">
        ${s.length?`<div class="dl-list">${s.map(m).join("")}</div>`:`<div class="info-panel"><p>${C("pyear.none")}</p></div>`}
      </section>`,t.paperGuide||n?.paperGuide)return;const f=u.lang==="as",v=x(t.name);V(e,{id:t.id,name:`${v} ${a} ${f?"প্ৰশ্নকাকত":"question paper"}`,count:s.length,h2:`${v} ${a} ${f?"প্ৰশ্নকাকত":"Question Paper"}`,items:s.map(g=>({name:g.name.replace(/\.pdf$/i,"").replace(/[-_]+/g," "),count:0})),faqs:f?[{q:`${v} ${a} ৰ প্ৰশ্নকাকতখন সমাধান কৰা নে নকৰা?`,a:"PDF ত অনুশীলনৰ বাবে প্ৰশ্নকাকত দিয়া আছে। প্ৰথমে নিজে লিখি উলিয়াওক, তাৰ পিছত axomexam.in ৰ সংশ্লিষ্ট উত্তৰ-কুঞ্জি বা টোকাৰ সৈতে মিলাই চাওক।"},{q:`${v} ${a} ৰ প্ৰশ্নকাকত ডাউনলোড কৰিব পাৰি নেকি?`,a:"হয়। প্ৰশ্নকাকতৰ কাষৰ ডাউনলোড বুটামেৰে PDF টো সংৰক্ষণ কৰি অফলাইনত অনুশীলন কৰিব পাৰে।"}]:[{q:`Is the ${v} ${a} paper a solved or unsolved paper?`,a:"The PDF contains the question paper for practice. Attempt it first, then cross-check your answers with the relevant answer key or study notes on axomexam.in."},{q:`Can I download the ${v} ${a} paper?`,a:"Yes. Use the download button beside the paper to save the PDF for offline practice."}]})}function Ao(e){const t=u.lang==="as";e.innerHTML=`
      <div class="success-modal-overlay" id="successPopup" style="position:fixed;inset:0;background:rgba(15,23,42,0.65);backdrop-filter:blur(5px);display:none;place-items:center;z-index:99999;opacity:0;transition:opacity 0.2s ease;">
        <div class="success-modal-card" style="background:var(--bg,#ffffff);color:var(--ink,#0f172a);border-radius:24px;padding:30px 24px;width:82%;max-width:300px;text-align:center;box-shadow:0 25px 50px -12px rgba(0,0,0,0.35);border:1px solid var(--line,#e2e8f0);">
          <div class="tick-circle" style="width:68px;height:68px;background:#10b981;border-radius:50%;display:grid;place-items:center;margin:0 auto 16px;box-shadow:0 8px 24px -4px rgba(16,185,129,0.5);">
            <svg viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" style="width:36px;height:36px;"><polyline points="20 6 9 17 4 12"></polyline></svg>
          </div>
          <h3 id="pop-title" style="font-size:1.25rem;font-weight:800;color:var(--ink,#0f172a);margin-bottom:4px;">${t?"সফলতাৰে প্ৰেৰণ হ'ল!":"Sent Successfully!"}</h3>
          <p id="pop-desc" style="font-size:0.84rem;color:var(--ink-soft,#64748b);font-weight:600;">${t?"আপোনাৰ বাৰ্তা লাভ কৰা হৈছে।":"Your message has been received."}</p>
        </div>
      </div>

      <div class="page-head">
        <nav class="breadcrumb"><a href="/">${t?"গৃহপৃষ্ঠা":"Home"}</a><span class="bc-sep">/</span><span>${t?"প্ৰশ্ন আগবঢ়াওক":"Submit Q&A"}</span></nav>
        <h1>${t?"প্ৰশ্ন আগবঢ়াওক":"Submit Q&A"}</h1>
      </div>

      <section class="section axo-main-content" data-axo-main-content="1" style="padding-bottom:24px;">
        <div class="info-panel" style="background:var(--bg,#ffffff); border:1px solid var(--border,#e2e8f0); border-radius:18px; padding:28px 24px; line-height:1.8; color:var(--ink-soft,#475569); max-width:900px; margin:0 auto; text-align:left;">
          ${t?`<h2 style="margin-top:0; color:var(--ink,#0f172a);">axomexam লৈ প্ৰশ্ন আগবঢ়াওক</h2>
          <p>axomexam এ পঢ়ুৱৈসকলে পঠিওৱা অনুশীলন প্ৰশ্ন গ্ৰহণ কৰে, সেই অসমৰ প্ৰতিযোগিতামূলক পৰীক্ষাসমূহৰ বাবে যিবোৰ ইয়াৰ পৰিসৰত আছে। প্ৰকাশৰ আগতে জমা দিয়া প্ৰশ্ন পৰ্যালোচনা কৰা হয়, গতিকে প্ৰশ্ন-সংগ্ৰহত একে মানদণ্ড বজাই ৰখা হয় আৰু প্ৰতিটো প্ৰকাশিত প্ৰশ্নৰ সৈতে উত্তৰ আৰু এটা ব্যাখ্যা থাকে।</p>
          <h3 style="color:var(--ink,#0f172a); margin-top:22px;">কি পঠিয়াব</h3>
          <ul style="margin:8px 0 0 20px; line-height:1.9;">
            <li>প্ৰশ্নৰ লিখনি, অনুগ্ৰহ কৰি অসমীয়া সংস্কৰণটো লগত ৰাখি।</li>
            <li>চাৰিটা বিকল্প, শুদ্ধ বিকল্পটো স্পষ্টভাৱে চিহ্নিত কৰি।</li>
            <li>কিয় সেই বিকল্পটো শুদ্ধ তাৰ এটা চুটি ব্যাখ্যা।</li>
            <li>প্ৰশ্নটো যি পৰীক্ষা আৰু বিষয়ৰ, তাৰ নাম।</li>
          </ul>
          <h3 style="color:var(--ink,#0f172a); margin-top:22px;">ইয়াৰ পিছত কি হয়</h3>
          <ul style="margin:8px 0 0 20px; line-height:1.9;">
            <li>মানক প্ৰসংগ সামগ্ৰীৰ সৈতে মিলাই জমা দিয়া প্ৰশ্নৰ শুদ্ধতা পৰীক্ষা কৰা হয়।</li>
            <li>গ্ৰহণ কৰা প্ৰশ্নসমূহ মিল থকা বিষয় বা পৰীক্ষাৰ শিতানত যোগ কৰা হয়।</li>
            <li>শুধৰণিৰ প্ৰয়োজন থকা প্ৰশ্ন এটা টোকাসহ ঘূৰাই দিয়া হয়।</li>
          </ul>
          <h3 style="color:var(--ink,#0f172a); margin-top:22px;">এটা ভাল প্ৰশ্ন লিখা</h3>
          <p>এটা উপযোগী অনুশীলন প্ৰশ্নই এটা স্পষ্ট তথ্য বা এটা স্পষ্ট পদক্ষেপ পৰীক্ষা কৰে, আৰু ভুল বিকল্পসমূহ স্পষ্টভাৱে ভুল নহৈ যুক্তিসংগত হোৱা উচিত। এটা তথ্যত সংখ্যা, তাৰিখ বা নাম থাকিলে, পঠিওৱাৰ আগতে মানক প্ৰসংগৰ সৈতে মিলাই চাওক, আৰু কোনটো প্ৰসংগ ব্যৱহাৰ কৰিলে তাক কওক। দুয়োটা ভাষাত লিখা একে প্ৰশ্ন বিশেষভাৱে স্বাগতম, কাৰণ ইয়াক অসমীয়া আৰু ইংৰাজী পৃষ্ঠাত একেলগে প্ৰকাশ কৰিব পাৰি।</p>
          <h3 style="color:var(--ink,#0f172a); margin-top:22px;">সংশোধন</h3>
          <p>প্ৰকাশিত প্ৰশ্নত ভুল দেখা পাইলে, পৃষ্ঠাৰ লিংক আৰু সংশোধন যোগাযোগ ফৰ্মৰ জৰিয়তে পঠিয়াওক। সংশোধনসমূহ নতুন প্ৰশ্নৰ দৰেই পৰীক্ষা কৰা হয় আৰু সাধাৰণতে কেইদিনমানৰ ভিতৰত প্ৰয়োগ কৰা হয়।</p>`:`<h2 style="margin-top:0; color:var(--ink,#0f172a);">Contributing questions to axomexam</h2>
          <p>axomexam accepts reader-submitted practice questions for the Assam competitive exams it covers. A submission is reviewed before it is published, so the question bank keeps a consistent standard and every published question carries an answer and an explanation.</p>
          <h3 style="color:var(--ink,#0f172a); margin-top:22px;">What to send</h3>
          <ul style="margin:8px 0 0 20px; line-height:1.9;">
            <li>The question text, ideally with the Assamese version alongside it.</li>
            <li>Four options with the correct one clearly marked.</li>
            <li>A short explanation of why that option is correct.</li>
            <li>The exam and subject the question belongs to.</li>
          </ul>
          <h3 style="color:var(--ink,#0f172a); margin-top:22px;">What happens next</h3>
          <ul style="margin:8px 0 0 20px; line-height:1.9;">
            <li>The submission is checked for accuracy against standard reference material.</li>
            <li>Accepted questions are added to the matching topic or exam section.</li>
            <li>Questions that need correction are returned with a note.</li>
          </ul>
          <h3 style="color:var(--ink,#0f172a); margin-top:22px;">Writing a good question</h3>
          <p>A useful practice question tests one clear fact or one clear step, and the wrong options should be plausible rather than obviously wrong. Where a fact has a number, a date or a name, check it against a standard reference before sending it, and say which reference you used. The same question written in both languages is especially welcome, because it can be published to the Assamese and English versions of the page together.</p>
          <h3 style="color:var(--ink,#0f172a); margin-top:22px;">Corrections</h3>
          <p>If you spot a mistake in a published question, send the page link and the correction through the contact form. Corrections are checked the same way as new questions and are usually applied within a few days.</p>`}
        </div>
      </section>

      <div class="form-wrapper" style="width:100%;max-width:540px;margin:20px auto 40px;background:var(--bg,#ffffff);color:var(--ink,#0f172a);border-radius:20px;border:1px solid var(--line,#e2e8f0);box-shadow:var(--card-shadow, 0 12px 36px -8px rgba(15,23,42,0.08));padding:30px 24px;display:flex;flex-direction:column;box-sizing:border-box;">
        <div class="form-header" style="display:flex;flex-direction:column;align-items:center;text-align:center;margin-bottom:22px;gap:12px;">
          <div class="lang-toggle" style="display:inline-flex;background:var(--bg-soft,#f1f5f9);border:1px solid var(--line,#e2e8f0);border-radius:99px;padding:3px;">
            <button type="button" class="lang-btn active" id="btn-en" style="border:none;background:#2563eb;color:#ffffff;padding:5px 14px;border-radius:99px;font-size:0.78rem;font-weight:700;cursor:pointer;transition:all 0.2s;">EN</button>
            <button type="button" class="lang-btn" id="btn-as" style="border:none;background:transparent;color:var(--ink-soft,#64748b);padding:5px 14px;border-radius:99px;font-size:0.78rem;font-weight:700;cursor:pointer;transition:all 0.2s;">অসমীয়া</button>
          </div>
          <div class="form-title" style="text-align:center;width:100%;">
            <h2 id="txt-title" style="font-size:1.35rem;font-weight:800;color:var(--ink,#0f172a);letter-spacing:-0.4px;">Submit Q&A Note</h2>
            <p id="txt-desc" style="margin-top:4px;font-size:0.84rem;color:var(--ink-soft,#64748b);">Contribute notes or feedback for aspirants.</p>
          </div>
        </div>

        <form id="qaForm" class="form-body" style="display:flex;flex-direction:column;gap:14px;">
          <input type="hidden" name="apiKey" value="sf_304846a9720d7354070bd57c">
          <input type="hidden" name="replyTo" value="support@axomexam.in">
          <input type="text" name="honeypot" style="display:none" tabindex="-1" autocomplete="off">

          <div class="field">
            <label id="lbl-name" for="name" style="display:block;font-size:0.82rem;font-weight:700;margin-bottom:5px;color:var(--ink,#0f172a);">Your Name</label>
            <input type="text" id="name" name="name" placeholder="e.g. Rahul Borah" required style="width:100%;padding:11px 14px;border-radius:12px;border:1.5px solid var(--line,#e2e8f0);background:var(--bg-soft,#f8fafc);color:var(--ink,#0f172a);font-size:0.92rem;outline:none;box-sizing:border-box;font-family:inherit;">
          </div>
          <div class="field">
            <label id="lbl-email" for="email" style="display:block;font-size:0.82rem;font-weight:700;margin-bottom:5px;color:var(--ink,#0f172a);">Email Address</label>
            <input type="email" id="email" name="email" placeholder="name@example.com" required style="width:100%;padding:11px 14px;border-radius:12px;border:1.5px solid var(--line,#e2e8f0);background:var(--bg-soft,#f8fafc);color:var(--ink,#0f172a);font-size:0.92rem;outline:none;box-sizing:border-box;font-family:inherit;">
          </div>
          <div class="field">
            <label id="lbl-topic" for="subject" style="display:block;font-size:0.82rem;font-weight:700;margin-bottom:5px;color:var(--ink,#0f172a);">Subject / Topic (Optional)</label>
            <input type="text" id="subject" name="subject" placeholder="e.g. Assam History, Science" style="width:100%;padding:11px 14px;border-radius:12px;border:1.5px solid var(--line,#e2e8f0);background:var(--bg-soft,#f8fafc);color:var(--ink,#0f172a);font-size:0.92rem;outline:none;box-sizing:border-box;font-family:inherit;">
          </div>
          <div class="field">
            <label id="lbl-question" for="question" style="display:block;font-size:0.82rem;font-weight:700;margin-bottom:5px;color:var(--ink,#0f172a);">Question (Optional)</label>
            <textarea id="question" name="question" rows="2" placeholder="Type the question here..." style="width:100%;min-height:55px;padding:11px 14px;border-radius:12px;border:1.5px solid var(--line,#e2e8f0);background:var(--bg-soft,#f8fafc);color:var(--ink,#0f172a);font-size:0.92rem;outline:none;resize:vertical;box-sizing:border-box;font-family:inherit;"></textarea>
          </div>
          <div class="field">
            <label id="lbl-answer" for="answer" style="display:block;font-size:0.82rem;font-weight:700;margin-bottom:5px;color:var(--ink,#0f172a);">Answer / Message (Optional)</label>
            <textarea id="answer" name="answer" rows="3" placeholder="Provide complete answer, steps or message..." style="width:100%;min-height:90px;padding:11px 14px;border-radius:12px;border:1.5px solid var(--line,#e2e8f0);background:var(--bg-soft,#f8fafc);color:var(--ink,#0f172a);font-size:0.92rem;outline:none;resize:vertical;box-sizing:border-box;font-family:inherit;"></textarea>
          </div>

          <div class="captcha-container" style="background:var(--bg-soft,#f8fafc);border:1.5px solid var(--line,#e2e8f0);border-radius:12px;padding:8px 12px;display:flex;align-items:center;justify-content:space-between;gap:8px;">
            <div class="captcha-left" style="display:flex;align-items:center;gap:8px;">
              <span class="captcha-label" id="lbl-captcha" style="font-size:0.8rem;font-weight:700;color:var(--ink-soft,#64748b);">Security:</span>
              <div class="captcha-badge-wrap" style="display:inline-flex;align-items:center;gap:4px;background:var(--bg,#ffffff);padding:3px 6px 3px 8px;border-radius:8px;border:1px solid var(--line,#cbd5e1);">
                <span class="captcha-math" id="math-expression" style="font-size:0.92rem;font-weight:800;color:#2563eb;user-select:none;">2 + 3 = ?</span>
                <button type="button" class="captcha-refresh-btn" id="btn-refresh-captcha" title="Change Captcha" style="border:none;background:transparent;color:var(--ink-faint,#94a3b8);width:24px;height:24px;display:grid;place-items:center;cursor:pointer;">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="width:14px;height:14px;"><path d="M21.5 2v6h-6M2.5 22v-6h6M2 11.5a10 10 0 0 1 18.8-4.3M22 12.5a10 10 0 0 1-18.8 4.3"/></svg>
                </button>
              </div>
            </div>
            <input type="number" id="captcha-answer" placeholder="Ans" required style="width:80px;text-align:center;font-weight:700;font-size:0.92rem;padding:7px 8px;background:var(--bg,#ffffff);color:var(--ink,#0f172a);border:1.5px solid var(--line,#cbd5e1);border-radius:8px;outline:none;-moz-appearance:textfield;">
          </div>

          <button type="submit" id="submitBtn" style="width:100%;padding:14px 20px;font-size:0.95rem;font-weight:700;border-radius:12px;margin-top:4px;cursor:pointer;border:none;background:#2563eb !important;color:#ffffff !important;box-shadow:0 6px 16px -4px rgba(37,99,235,0.45);transition:all 0.2s ease;">
            <span id="txt-btn">Submit</span>
          </button>

          <div id="form-error" class="error-msg" style="padding:10px 12px;border-radius:12px;font-size:0.84rem;font-weight:600;display:none;text-align:center;background:#fef2f2;color:#dc2626;border:1px solid #fecaca;"></div>
        </form>
      </div>
    `;const a={en:{title:"Submit Q&A Note",desc:"Contribute notes or feedback for aspirants.",name:"Your Name",namePh:"e.g. Rahul Borah",email:"Email Address",emailPh:"name@example.com",topic:"Subject / Topic (Optional)",topicPh:"e.g. Assam History, Science",question:"Question (Optional)",questionPh:"Type the question here...",answer:"Answer / Message (Optional)",answerPh:"Provide complete answer, steps or message...",captcha:"Security:",captchaPh:"Ans",btn:"Submit",submitting:"Submitting...",captchaError:"Incorrect math answer! Please try again.",popTitle:"Sent Successfully!",popDesc:"Your message has been received."},as:{title:"প্ৰশ্ন প্ৰেৰণ কৰক (Submit Q&A)",desc:"প্ৰশ্ন বা বাৰ্তা জমা দি শিক্ষাৰ্থীসকলক সহায় কৰক।",name:"আপোনাৰ নাম",namePh:"যেনে: ৰাহুল বৰা",email:"ইমেইল ঠিকনা",emailPh:"name@example.com",topic:"বিষয় / অধ্যায় (ঐচ্ছিক)",topicPh:"যেনে: অসম বুৰঞ্জী, বিজ্ঞান",question:"প্ৰশ্ন (ঐচ্ছিক)",questionPh:"প্ৰশ্নটো ইয়াত লিখক...",answer:"উত্তৰ বা বাৰ্তা (ঐচ্ছিক)",answerPh:"সম্পূৰ্ণ উত্তৰ বা বাৰ্তা ইয়াত লিখক...",captcha:"সুৰক্ষা:",captchaPh:"উত্তৰ",btn:"জমা দিয়ক",submitting:"প্ৰেৰণ হৈ আছে...",captchaError:"অংকৰ উত্তৰ ভুল হৈছে! পুনৰ চেষ্টা কৰক।",popTitle:"সফলতাৰে প্ৰেৰণ হ'ল!",popDesc:"আপোনাৰ বাৰ্তা লাভ কৰা হৈছে।"}};let s=u.lang==="as"?"as":"en",n=0;function o(){const r=Math.floor(Math.random()*9)+1,p=Math.floor(Math.random()*9)+1;n=r+p,b("#math-expression").textContent=`${r} + ${p} = ?`,b("#captcha-answer").value=""}function i(r){s=r;const p=b("#btn-en"),h=b("#btn-as");r==="en"?(p.style.background="#2563eb",p.style.color="#ffffff",h.style.background="transparent",h.style.color="var(--ink-soft,#64748b)"):(h.style.background="#2563eb",h.style.color="#ffffff",p.style.background="transparent",p.style.color="var(--ink-soft,#64748b)");const m=a[r];b("#txt-title").textContent=m.title,b("#txt-desc").textContent=m.desc,b("#lbl-name").textContent=m.name,b("#name").placeholder=m.namePh,b("#lbl-email").textContent=m.email,b("#email").placeholder=m.emailPh,b("#lbl-topic").textContent=m.topic,b("#subject").placeholder=m.topicPh,b("#lbl-question").textContent=m.question,b("#question").placeholder=m.questionPh,b("#lbl-answer").textContent=m.answer,b("#answer").placeholder=m.answerPh,b("#lbl-captcha").textContent=m.captcha,b("#captcha-answer").placeholder=m.captchaPh,b("#txt-btn").textContent=m.btn,b("#pop-title").textContent=m.popTitle,b("#pop-desc").textContent=m.popDesc}function l(){const r=b("#successPopup");r.style.display="grid",r.style.opacity="1",setTimeout(()=>{r.style.opacity="0",setTimeout(()=>{r.style.display="none"},200)},2e3)}b("#btn-en").addEventListener("click",()=>i("en")),b("#btn-as").addEventListener("click",()=>i("as")),b("#btn-refresh-captcha").addEventListener("click",o),i(s),b("#qaForm").addEventListener("submit",async function(r){r.preventDefault();const p=b("#form-error");if(p.style.display="none",parseInt(b("#captcha-answer").value,10)!==n){p.textContent=a[s].captchaError,p.style.display="block",o();return}const m=b("#submitBtn"),f=b("#txt-btn");m.disabled=!0,f.textContent=a[s].submitting;const v=b("#subject").value.trim()||"General Note",g=b("#question").value.trim()||"N/A",y=b("#answer").value.trim()||"N/A",w={apiKey:"sf_304846a9720d7354070bd57c",replyTo:"support@axomexam.in",name:b("#name").value.trim(),email:b("#email").value.trim(),subject:`[axomexam Submission] ${v}`,message:`Topic: ${v}

Question:
${g}

Answer/Message:
${y}

Sent to: support@axomexam.in`};try{const A=await(await fetch("https://api.staticforms.dev/submit",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(w)})).json();A.success?(b("#qaForm").reset(),o(),l()):(p.textContent=A.message||"Failed to submit. Please try again.",p.style.display="block")}catch{p.textContent="Network error. Please check your connection.",p.style.display="block"}finally{m.disabled=!1,f.textContent=a[s].btn}}),o()}function xs(e){const t=window.AXOLeaderboardUI;if(t&&typeof t.beforeFinalSubmit=="function")try{t.beforeFinalSubmit(e);return}catch{}e()}function Co(e,t,a,s){const n=[];return u.topicIndex.forEach(o=>{o.cat.id===e.id&&(t&&t!=="all"&&(!o.sub||o.sub.id!==t)||a&&(!o.section||o.section.id!==a)||s&&o.topic.id!==s||n.push(o))}),n}async function So(e){if(e.every(s=>s.options||s.options_en))return e;const t=await fetch("/data/mock-options/gk/assam-governors.json",{cache:"no-store"});if(!t.ok)throw new Error("Governor mock options unavailable");const a=await t.json();return e.map(s=>{if(s.options||s.options_en)return s;const n=a[s.q?.en];if(!Array.isArray(n)||n.length!==3||!s.a?.en||!s.a?.as)return s;const o=Jt([...n,s.a]);return{...s,options:o,correct:o.indexOf(s.a)}})}async function Eo(e,t,a,s){const n=Co(e,t,a,s);if(!n.length)return[];const o=await Promise.all(n.map(l=>API.getTopic(l.cat.id,l.topic.id,l.sub&&l.sub.id,l.cat&&l.cat.contentLayout).then(r=>({d:r,rec:l})).catch(()=>null))),i=[];for(const l of o){if(!l||!l.d)continue;let r=Array.isArray(l.d)?l.d:Array.isArray(l.d.questions)?l.d.questions:[];if(e.id==="gk"&&l.rec.topic.id==="assam-governors")try{r=await So(r)}catch(p){console.warn("Could not load governor mock options",p)}r.forEach(p=>{const h={en:B(p,"question","en"),as:B(p,"question","as")},m={en:B(p,"answer","en"),as:B(p,"answer","as")},f=K(p,"en"),v=K(p,"as"),g=Array.isArray(p.options)?p.options:[];let y=[];if(f.length||v.length){const $=Math.max(f.length,v.length);for(let A=0;A<$;A++){const T=g[A];y.push({en:f[A]||"",as:v[A]||"",fig:T&&typeof T=="object"&&typeof T.fig=="string"?T.fig:""})}}let w=0;if(typeof p.correct=="string"){const A=p.correct.trim().toLowerCase().charCodeAt(0);A>=97&&A<=101&&(w=A-97)}else if(typeof p.a=="string"){const A=p.a.trim().toLowerCase().charCodeAt(0);A>=97&&A<=101&&(w=A-97)}else Number.isInteger(p.correct_index)?w=p.correct_index:Number.isInteger(p.correct)?w=p.correct:Number.isInteger(p.answer)&&(w=p.answer);e.id==="gk"&&s&&(w=ya(p),w<0||w>=y.length||y.length<2||!h.en||!h.as||y.some($=>!$.en||!$.as))||i.push({q:h,a:m,fig:typeof p.fig=="string"?p.fig:"",table:p.table||null,options:y.length>=2?y:null,correct:w,topicTitle:l.rec.title,catId:l.rec.cat.id})})}return i}function Jt(e){const t=e.slice();for(let a=t.length-1;a>0;a--){const s=Math.floor(Math.random()*(a+1));[t[a],t[s]]=[t[s],t[a]]}return t}function yt(){u.mock&&u.mock.timerId&&(clearInterval(u.mock.timerId),u.mock.timerId=null)}let wt=!1,ze="";function ys(){if(!wt){wt=!0,ze=location.href;try{history.pushState({axoMockGuard:Date.now()},"",ze)}catch{}}}function Xt(){wt=!1}function ws(){if(Xt(),yt(),u.mock=null,at(!1),history.state&&history.state.axoMockGuard){history.back();return}if(ze){lt(ze);return}lt(E("/mock-test"))}function Mo(){if(!wt||!u.mock||!u.mock.started)return!1;const e=!!document.getElementById("confirm-modal");try{history.pushState({axoMockGuard:Date.now()},"",ze||location.href)}catch{}return e||Fe({title:"Leave Mock Test?",message:"Are you sure you want to leave the mock test? Your current progress will be lost.",confirmText:"Yes, Leave",cancelText:"Stay",onConfirm:ws}),!0}function Fe({title:e,message:t,confirmText:a,cancelText:s,onConfirm:n}){const o=b("#confirm-modal");o&&o.remove();const i=document.createElement("div");i.id="confirm-modal",i.className="read-modal",i.innerHTML=`
      <div class="read-modal-backdrop"></div>
      <div class="read-modal-box confirm-modal-box" role="dialog">
        <h3 style="font-size:1.12rem; margin-bottom:9px;">${c(e)}</h3>
        <p style="color:var(--ink-soft); font-size:.9rem; margin-bottom:18px; line-height:1.55;">${c(t)}</p>
        <div style="display:flex; gap:10px; justify-content:center;">
          <button class="btn btn-outline" id="modal-cancel-btn" style="flex:1;">${c(s||"Cancel")}</button>
          <button class="btn btn-primary" id="modal-confirm-btn" style="flex:1;">${c(a||"Confirm")}</button>
        </div>
      </div>`,document.body.appendChild(i),b("#modal-cancel-btn",i).addEventListener("click",()=>i.remove()),b(".read-modal-backdrop",i).addEventListener("click",()=>i.remove()),b("#modal-confirm-btn",i).addEventListener("click",()=>{i.remove(),n&&n()})}function Zt(e){return e?e.id==="english"?[{id:"grammar",name:{en:"Grammar",as:"ব্যাকৰণ"}},{id:"vocabulary",name:{en:"Vocabulary",as:"শব্দভাণ্ডাৰ"}}]:e.id==="computer"?[{id:"comp-fundamentals",name:{en:"Fundamentals",as:"মৌলিক"}},{id:"ms-office",name:{en:"MS Office",as:"MS Office"}}]:e.subcategories||[]:[]}function Oi(e){return!e||!e.length?!1:!!(e[0]==="category"&&e[1]==="english"||e[0]==="topic"&&e[1]==="english"||e[0]==="mock-test"&&e[1]==="english"||e[0]==="category"&&e[1]==="articles"&&e[2]==="english"||e[0]==="exams"&&/english/i.test(e[2]||""))}function qo(e,t){if(t.length===1)return Yo(e);const a=t[1],s=u.categories.find(r=>r.id===a);if(!s)return U(e);const n=t[2],o=t[3],i=t[4];if(a==="gk"&&n==="start")return history.replaceState(null,"",E("/mock-test/gk/")),As(e,s);if(n&&n.startsWith("topic-")||t.includes("start"))return Oe(e,s,n,o,i);const l=Zt(s);if(!n&&l.length)return As(e,s);if(n&&!o){const r=l.find(p=>p.id===n);return r?Bo(e,s,r):Oe(e,s,n,null,null)}if(n&&o){const r=l.find(h=>h.id===n);if(!r)return U(e);if(/^set-\d+$/.test(o)){const h=parseInt(o.replace("set-",""),10);return h>=1&&h<=Pe?ei(e,s,r,h):U(e)}const p=(r.sections||[]).find(h=>h.id===o);if(p&&p.topics&&p.topics.length){const h=new URLSearchParams(location.search).get("topic");return a==="gk"&&h&&p.topics.some(m=>m.id===h)?Oe(e,s,r.id,p.id,h):Vo(e,s,r,p)}return Oe(e,s,n,o,null)}return Oe(e,s,null,null,null)}function ea(){return(u.exams||[]).filter(Qe)}async function Po(e,t){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("mock.loading")}</p></div>`,await de();const a=t[1],s=t[2];if(!a)return To(e);const n=pe(a);if(!n)return U(e);if(!Qe(n))return ks(e,n);const o=s&&/^set-(\d+)$/.exec(s);return o?da(n.id)?jo(e,n,parseInt(o[1],10)):Do(e,n,parseInt(o[1],10)):s?U(e):Io(e,n)}async function kt(e){const t=`exw:${e}`;if(u.examMockSetCache&&u.examMockSetCache[t])return u.examMockSetCache[t];let a=null;const s=await API.getExamMockIndex(e);if(s&&s.sets.length)a={sets:s.sets.slice().sort((n,o)=>n-o),questions:s.questions||0};else{const n=await Promise.all(Array.from({length:Pe},(r,p)=>API.getExamMockSet(e,p+1))),o=[];for(let r=1;r<=Pe;r++){const p=n[r-1];if(p&&Array.isArray(p.questions)&&p.questions.length)o.push(r);else break}const i=n[0],l=i&&Array.isArray(i.questions)?i.questions.length:0;a={sets:o,questions:l}}return u.examMockSetCache=u.examMockSetCache||{},u.examMockSetCache[t]=a,a}const $t={en:"Assam Police Combo",as:"অসম আৰক্ষী কম্বো"};function ks(e,t){const a=t.id==="assam-police-combo",s=a?$t.en:k(t.title,"en"),n=a?$t.as:k(t.title,"as"),o=k(t.subtitle,"en"),i=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${E("/exam-wise-mock-test")}">${d("mock.examwise.title")}</a><span class="bc-sep">/</span>
          <span>${c(a&&q()?n:s)}</span>
        </nav>
      </div>`;if(a){const l=q();e.innerHTML=i+`
        <div class="exw-hero" style="--c:${G(t)}">
          <span class="exw-hero-thumb"><img src="${c(t.logo||t.cover)}" alt="" decoding="async"></span>
          <div class="exw-hero-body">
            <span class="exw-hero-chip">${c(d("exams.comingSoon"))}</span>
            <h1 class="exw-hero-title">${l?n:s}</h1>
            <span class="exw-hero-sub">${l?"মক টেষ্টৰ প্ৰশ্নকাকত প্ৰস্তুত কৰি থকা হৈছে।":"Mock papers are being prepared."}</span>
            <div class="exw-hero-stats">
              <a class="exw-stat" href="${E("/exam-wise-mock-test/")}"><span aria-hidden="true">←</span><b>${l?"আন মক টেষ্টসমূহ":"Other mock tests"}</b></a>
            </div>
          </div>
        </div>`;return}e.innerHTML=i+`
      <div class="exam-soon-panel" style="--ebk:${G(t)}">
        <span class="exam-soon-ico">${xe.default}</span>
        <h1>${c(s)}${n&&n!==s?` <span class="exam-soon-as">${c(n)}</span>`:""}</h1>
        ${o?`<p class="exam-soon-sub">${c(o)}</p>`:""}
        <span class="exam-soon-chip">${d("exams.comingSoon")}</span>
        <p class="exam-soon-msg">${c(d("mock.examwise.comingSoonMsg"))}</p>
        <a class="btn btn-accent" href="${E("/exam-wise-mock-test")}">${d("mock.examwise.back")}</a>
      </div>`}async function To(e){const t=Gs(u.exams||[]),a={};await Promise.all(t.filter(Qe).map(async n=>{a[n.id]=await kt(n.id)}));const s=t.map((n,o)=>{const i=a[n.id]&&a[n.id].sets.length||0,l=i>0,r=a[n.id]&&a[n.id].questions||100,p=n.id==="assam-police-combo",h=p?$t.en:k(n.title,"en"),m=p?$t.as:k(n.title,"as"),f=k(n.subtitle,"en"),v=p?"":k(n.subtitle,"as"),g=n.logo?String(n.logo):n.cover?String(n.cover):"",y=E(`/exam-wise-mock-test/${encodeURIComponent(n.id)}/`),w=`<span class="exw-thumb-fallback" aria-hidden="true">${c(n.icon||h.slice(0,3).toUpperCase())}</span>`,$=g?`${w}<img class="exw-thumb-img" src="${c(g)}" alt="${c(ts(n,u.lang))}" loading="lazy" decoding="async" onerror="this.remove()">`:w,A=l?`<span class="exw-badge exw-badge-live">${c(d("mock.examwise.live"))}</span>`:`<span class="exw-badge exw-badge-soon">${c(d("exams.comingSoon"))}</span>`,T=l?c(ie("mock.examwise.fullPaperMetaSets",{n:r,s:i})):p?q()?"সম্পূৰ্ণ প্ৰশ্নকাকতৰ মক টেষ্ট":"Full paper mock test":c(f||d("exams.comingSoon"));return`
        <a class="exw-card reveal ${l?"":"is-soon"}" style="--c:${G(n)}" data-delay="${o*50}" href="${y}">
          <span class="exw-thumb">${$}${A}</span>
          <span class="exw-body">
            <span class="exw-title">${c(h)}</span>
            ${m&&m!==h?`<span class="exw-as">${c(m)}</span>`:""}
            ${v&&v!==f?`<span class="exw-sub">${c(v)}</span>`:""}
            <span class="exw-meta">${T}</span>
          </span>
          <span class="exw-go" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg></span>
        </a>`}).join("");e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <span>${d("mock.examwise.title")}</span>
        </nav>
        <h1>${d("mock.examwise.title")}</h1>
        <p class="page-desc">${d("mock.examwise.desc")}</p>
      </div>
      <section class="section" style="padding-bottom:46px;">
        <div class="mt-topics-head"><h2>${d("mock.examwise.chooseExam")}</h2><p>${d("mock.examwise.chooseExamSub")}</p></div>
        <div class="exw-grid">${s}</div>
      </section>`,H(),Xe(e,Lo(a))}function Lo(e){e=e||{};const t=ea().map(a=>k(a.title,"en")).join(", ")||"Assam Police, ADRE Grade III and ADRE Grade IV";return{name:d("mock.examwise.title"),noDefaults:!0,h2:"Exam-wise mock tests for Assam recruitment exams",info:"A subject-wise mock test drills one topic. An exam-wise mock test does the opposite: it hands you a complete question paper — every subject of the exam mixed together, in the order the real paper uses, with a live timer running while you attempt it. That is the part most candidates never practise, and it is where the real paper surprises them.",items:ea().map(a=>({name:k(a.title,"en"),count:e[a.id]&&e[a.id].questions||100,unit:"questions per set"})),tips:["Open the exam that matches your recruitment.","Pick a full paper set — start with Set 1 and move up.","Choose your question language and start the timed test.","Submit to get an instant score, then read the bilingual answer review for every question."],faqs:[{q:"What is an exam-wise mock test?",a:"An exam-wise mock test is a single full-length paper that mixes every subject of one recruitment exam — for example Assam Police or ADRE Grade III — and runs under a live timer, so it works exactly like the real examination hall instead of a single-subject practice drill."},{q:"How many questions are in each set?",a:"Each full paper set carries the same number of bilingual questions as the real exam paper — 100 for Assam Police, 150 for ADRE Grade III — with four options each, an answer key and a short explanation in both Assamese and English."},{q:"Are the mock tests different for each exam?",a:`Yes. Each exam has its own separate sets built from its own syllabus and question bank — ${t} are kept apart.`},{q:"Are these mock tests free?",a:"Yes. Every exam-wise mock test on axomexam is 100% free and can be reattempted as many times as you like."},{q:"Can I practise in Assamese?",a:"Yes. Every question, option and explanation is available in both Assamese and English, and you can choose the question language before the test begins."}]}}async function Io(e,t){const a=k(t.title,"en"),s=k(t.title,"as"),n=k(t.subtitle,"en"),o=k(t.subtitle,"as"),i=await kt(t.id),l=i.sets;if(!l.length)return ks(e,t);const r=i.questions||100,p=Math.max(ca,...l.length?l:[0]),h=new Set(l),m=G(t),f=t.logo?String(t.logo):"",v=f||(t.cover?String(t.cover):""),g=[{ico:'<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h10"/>',label:d("mock.examwise.statSets"),value:String(l.length)},{ico:'<circle cx="12" cy="12" r="9"/><path d="M12 8v4"/><path d="M12 16h.01"/>',label:d("mock.examwise.statQuestions"),value:String(r)},{ico:'<path d="M4 5h16v14H4z"/><path d="M8 9h8"/><path d="M8 13h5"/>',label:d("mock.examwise.statLangs"),value:"অসমীয়া / EN"},{ico:'<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/>',label:d("mock.examwise.statMode"),value:d("mock.examwise.modeTimed")}],y=Array.from({length:p},(w,$)=>{const A=$+1;return h.has(A)?`
        <a class="set-card reveal" href="${E("/exam-wise-mock-test")}/${encodeURIComponent(t.id)}/set-${A}" style="--cat:${m}" data-delay="${$*40}">
          <span class="set-card-head">
            <span class="set-num">${String(A).padStart(2,"0")}</span>
            <span class="set-status">${d("mock.examwise.available")}</span>
          </span>
          <span class="set-name">${d("mock.examwise.fullPaperSet")} ${A}</span>
          <span class="set-meta">${c(ie("mock.examwise.setMetaN",{n:r}))}</span>
          <span class="set-go">
            <span>${d("mock.examwise.start")}</span>
            <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
          </span>
        </a>`:`
        <div class="set-card set-card-locked reveal" style="--cat:${m}" data-delay="${$*40}">
          <span class="set-card-head">
            <span class="set-num">${String(A).padStart(2,"0")}</span>
            <span class="set-status set-status-locked">${d("exams.comingSoon")}</span>
          </span>
          <span class="set-name">${d("mock.examwise.fullPaperSet")} ${A}</span>
          <span class="set-meta">${d("mock.examwise.notPublished")}</span>
        </div>`}).join("");e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${E("/exam-wise-mock-test")}">${d("mock.examwise.title")}</a><span class="bc-sep">/</span>
          <span>${c(a)}</span>
        </nav>
      </div>

      <div class="exw-hero" style="--c:${m}">
        <span class="exw-hero-thumb">
          ${v?`<img src="${c(v)}" alt="${c(f?ts(t,u.lang):Gt(t,u.lang))}" loading="eager" decoding="async" onerror="this.remove()">`:`<span class="exw-hero-fallback">${c(t.icon||a.slice(0,2).toUpperCase())}</span>`}
        </span>
        <span class="exw-hero-body">
          <span class="exw-hero-chip">${c(d("mock.examwise.title"))}</span>
          <h1 class="exw-hero-title">${c(a)}${s&&s!==a?` <span class="exw-hero-as" lang="as">${c(s)}</span>`:""}</h1>
          ${o&&o!==n?`<span class="exw-hero-sub" lang="as">${c(o)}</span>`:n?`<span class="exw-hero-sub">${c(n)}</span>`:""}
          <span class="exw-hero-stats">
            ${g.map(w=>`<span class="exw-stat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${w.ico}</svg><b>${c(w.value)}</b>${c(w.label)}</span>`).join("")}
          </span>
        </span>
      </div>

      ${da(t.id)?"":`
      <div class="upgrade-banner" role="status">
        <span class="upgrade-dot" aria-hidden="true"></span>
        <span>${d("mock.examwise.upgradeBanner")}</span>
        <span class="upgrade-banner-as" lang="as">${d("mock.examwise.upgrade.msg")}</span>
      </div>`}

      <section class="section" style="padding-bottom:46px;">
        <div class="mt-topics-head">
          <h2>${d("mock.examwise.setsHead")}</h2>
          <p>${d("mock.examwise.setsHeadSub")}</p>
        </div>
        <div class="set-grid">${y}</div>
      </section>

      <section class="section" style="padding-bottom:52px;">
        <div class="mt-block exw-howto">
          <div class="mt-label">${d("mock.examwise.howItWorks")}</div>
          <ol class="exw-howto-list">
            <li><span class="exw-howto-num">1</span>${d("mock.examwise.how1")}</li>
            <li><span class="exw-howto-num">2</span>${d("mock.examwise.how2")}</li>
            <li><span class="exw-howto-num">3</span>${d("mock.examwise.how3")}</li>
          </ol>
        </div>
      </section>`,H(),Xe(e,Ro(t,a,l.length,r))}function Ro(e,t,a,s){const n=s||100,o=(e.sections||[]).filter(l=>l.id!=="syllabus").map(l=>k(l.title,"en")||l.id),i=k(e.subtitle,"en");return{name:t,noDefaults:!0,h2:`${t} full-paper mock test`,info:`The ${t} mock test on this page is a full paper, not a single-subject practice set. Each of the ${a} sets mixes every subject of the ${t}${i?` (${i})`:""} paper and runs to a fixed length of ${n} questions under a live timer, so you practise the paper end to end the way it is actually set.`,items:o.map(l=>({name:l})),tips:["Attempt one set fully under the timer before checking any answer.","Note every wrong answer and the subject it belongs to.","Revise that subject in the exam book, then attempt the next set.","Compare your set-to-set scores to track whether accuracy is improving."],faqs:[{q:`What is the ${t} mock test?`,a:`It is a full-length, timed mock test for the ${t} recruitment exam. Each set mixes every subject of the paper and carries ${n} bilingual questions with answers and explanations.`},{q:"How many full papers are there?",a:`There are ${a} full paper sets for ${t}. Every set is a complete ${n}-question paper.`},{q:`Which subjects are covered in the ${t} paper?`,a:o.join(", ")+"."},{q:"Is the test timed?",a:"Yes. Every set runs on a live timer so you learn to manage your time the way you must in the real examination hall."},{q:"Are answers and explanations given?",a:"Yes. After you submit, you see your score and a bilingual review of every question with the correct answer and a short explanation."}]}}async function Do(e,t,a){const s=k(t.title,"en"),n=G(t),o=`${d("mock.examwise.fullPaperSet")} ${a}`,i=[{key:"mock.examwise.upgrade.step1",state:"done"},{key:"mock.examwise.upgrade.step2",state:"active"},{key:"mock.examwise.upgrade.step3",state:""}];u.mock=null,e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
          <a href="${E("/exam-wise-mock-test")}">${d("mock.examwise.title")}</a><span class="bc-sep">/</span>
          <a href="${E("/exam-wise-mock-test")}/${encodeURIComponent(t.id)}">${c(s)}</a><span class="bc-sep">/</span>
          <span>${c(o)}</span>
        </nav>
        <h1>${c(s)} — ${c(o)}</h1>
        <p class="page-desc">${d("mock.examwise.setup.desc")}</p>
      </div>

      <div class="mt-setup">
        <div class="mt-hero" style="--cat:${n}">
          <span class="mt-hero-icon"><span class="cat-svg">${Nt({id:"gk"})}</span></span>
          <span style="min-width:0;">
            <span class="mt-hero-cat">${c(s)}</span>
            <span class="mt-hero-title">${c(o)}</span>
            <span class="mt-hero-chips">
              <span class="mt-chip">${(await kt(t.id)).questions||100} ${d("mock.questions")}</span>
              <span class="mt-chip">অসমীয়া / English</span>
            </span>
          </span>
        </div>

        <div class="upgrade-panel upgrade-panel-inline" style="--c:${n}">
          <span class="upgrade-badge"><span class="upgrade-dot" aria-hidden="true"></span>${c(D("mock.examwise.upgrade.badge","en"))}</span>
          <h2 class="upgrade-title">${c(D("mock.examwise.upgrade.title","en"))}</h2>
          <p class="upgrade-as" lang="as">${c(D("mock.examwise.upgrade.title","as"))}</p>
          <p class="upgrade-msg">${c(D("mock.examwise.upgrade.msg","en"))}</p>
          <p class="upgrade-msg upgrade-as" lang="as">${c(D("mock.examwise.upgrade.msg","as"))}</p>
          <span class="upgrade-eta">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>
            ${c(D("mock.examwise.upgrade.eta","en"))}
          </span>
          <ul class="upgrade-steps">
            ${i.map(r=>`
              <li class="upgrade-step ${r.state}">
                <span class="upgrade-step-ico">${r.state==="done"?'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.2 4.2L19 7"/></svg>':'<span class="upgrade-spin"></span>'}</span>
                <span>
                  <span>${c(D(r.key,"en"))}</span>
                  <span class="upgrade-step-as" lang="as">${c(D(r.key,"as"))}</span>
                </span>
              </li>`).join("")}
          </ul>
        </div>

        <div class="mt-block">
          <div class="mt-label">${d("mock.examwise.lang")} <span>প্ৰশ্নৰ ভাষা</span></div>
          <div class="mt-segmented">
            <button type="button" class="mt-seg-btn active" data-mocklang="as"><span class="mt-seg-ico">অ</span> অসমীয়া (Assamese)</button>
            <button type="button" class="mt-seg-btn" data-mocklang="en"><span class="mt-seg-ico">A</span> English</button>
          </div>
        </div>

        <div class="mt-block">
          <div class="mt-label">${d("mock.examwise.instructions")} <span>নিৰ্দেশনা</span></div>
          <p class="mt-sub">${d("mock.examwise.instructionsSub")}</p>
          <ul class="mt-rules">
            <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg><span>${d("mock.examwise.rule1")}<span class="mt-rule-as" lang="as">${D("mock.examwise.ruleAs1","as")}</span></span></li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/></svg><span>${d("mock.examwise.rule2")}<span class="mt-rule-as" lang="as">${D("mock.examwise.ruleAs2","as")}</span></span></li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/></svg><span>${d("mock.examwise.rule3")}<span class="mt-rule-as" lang="as">${D("mock.examwise.ruleAs3","as")}</span></span></li>
          </ul>
        </div>

        <div class="mt-ready">
          <span class="mt-ready-txt"><b>${d("mock.examwise.readyTitle")}</b><span>${d("mock.examwise.readySub")}</span></span>
          <button class="btn mt-start" id="mock-begin-btn">${d("mock.begin")} →</button>
        </div>
      </div>`;const l=b("#mock-begin-btn",e);l&&l.addEventListener("click",()=>$s()),M("[data-mocklang]",e).forEach(r=>{r.addEventListener("click",()=>{M("[data-mocklang]",e).forEach(p=>p.classList.remove("active")),r.classList.add("active")})}),$s(),Xe(e,Ho(t,s,a,(await kt(t.id)).questions))}function Ho(e,t,a,s){const n=s||100,o=(e.sections||[]).filter(i=>i.id!=="syllabus").map(i=>k(i.title,"en")||i.id).join(", ");return{name:`${t} Full Paper Set ${a}`,noDefaults:!0,h2:`${t} Full Paper Set ${a}`,info:`Full Paper Set ${a} of the ${t} exam-wise mock test is a complete ${n}-question paper that mixes every subject of the exam — ${o} — and runs under a live timer, exactly like the real test. When you start this set you choose your question language (Assamese or English) and the timer begins. On submit you get an instant score along with the correct answer and a short explanation for every question, in both languages.`,tips:["Pick your question language.","Start the timer and attempt the whole paper without pausing.","Submit and review the explanations for the questions you missed.","Reattempt the set later and compare your score."],faqs:[{q:`How many questions are in ${t} Full Paper Set ${a}?`,a:`${n} bilingual questions with four options each, covering every subject of the paper.`},{q:`Is ${t} Set ${a} timed?`,a:"Yes. The set runs on a live timer from the moment you start, so it works like the real examination."},{q:"Can I see the answers?",a:"Yes. After you submit, every question shows the correct option and a short explanation in both Assamese and English."},{q:"Can I reattempt this set?",a:"Yes. All sets are free and unlimited — you can reattempt any set as many times as you like."}]}}function $s(){const e=b("#examwise-upgrade-modal");e&&e.remove();const t=document.createElement("div");t.id="examwise-upgrade-modal",t.className="read-modal upgrade-modal",t.innerHTML=`
      <div class="read-modal-backdrop"></div>
      <div class="read-modal-box upgrade-modal-box" role="dialog" aria-modal="true" aria-label="${c(d("mock.examwise.upgrade.popupTitle"))}">
        <span class="upgrade-modal-ico" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
            <path d="M12 3v3"/><path d="M12 18v3"/><path d="M3 12h3"/><path d="M18 12h3"/>
            <path d="M5.6 5.6l2.1 2.1"/><path d="M16.3 16.3l2.1 2.1"/><path d="M18.4 5.6l-2.1 2.1"/><path d="M7.7 16.3l-2.1 2.1"/>
            <circle cx="12" cy="12" r="3.4"/>
          </svg>
        </span>
        <span class="upgrade-badge">
          <span class="upgrade-dot" aria-hidden="true"></span>
          ${c(D("mock.examwise.upgrade.badge","en"))}
        </span>
        <h3 class="upgrade-modal-title">${c(D("mock.examwise.upgrade.popupTitle","en"))}</h3>
        <p class="upgrade-modal-as" lang="as">${c(D("mock.examwise.upgrade.popupTitle","as"))}</p>
        <p class="upgrade-modal-msg">${c(D("mock.examwise.upgrade.popupMsg","en"))}</p>
        <p class="upgrade-modal-msg upgrade-modal-as" lang="as">${c(D("mock.examwise.upgrade.popupMsg","as"))}</p>
        <span class="upgrade-eta">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>
          ${c(D("mock.examwise.upgrade.eta",u.lang))}
        </span>
        <button type="button" class="btn btn-primary" id="upgrade-modal-ok">${c(D("mock.examwise.upgrade.ok",u.lang))}</button>
      </div>`,document.body.appendChild(t);const a=()=>t.remove();b("#upgrade-modal-ok",t).addEventListener("click",a),b(".read-modal-backdrop",t).addEventListener("click",a)}async function jo(e,t,a){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("mock.loading")}</p></div>`;const s=await API.getExamMockSet(t.id,a),o=(s&&Array.isArray(s.questions)?s.questions:[]).map(Cs).filter(h=>h&&h.options&&h.options.length>=2),i=s&&s.blueprint?s.blueprint:null,l=k(t.title,"en"),r=k(t.title,"as"),p=`${d("mock.examwise.fullPaperSet")} ${a}`;if(!o.length){e.innerHTML=`
        <div class="page-head">
          <nav class="breadcrumb">
            <a href="${q()?"/as/":"/"}">${d("breadcrumb.home")}</a><span class="bc-sep">/</span>
            <a href="${E("/exam-wise-mock-test")}">${d("mock.examwise.title")}</a><span class="bc-sep">/</span>
            <a href="${E("/exam-wise-mock-test")}/${encodeURIComponent(t.id)}">${c(l)}</a><span class="bc-sep">/</span>
            <span>${c(p)}</span>
          </nav>
        </div>
        <div class="qa-empty" style="padding:60px 20px;">
          <div class="big"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/></svg></div>
          <p>${d("mock.noQuestions")}</p>
          <div style="margin-top:18px;"><a class="btn btn-outline" href="${E("/exam-wise-mock-test")}/${encodeURIComponent(t.id)}">← ${d("mock.examwise.back")}</a></div>
        </div>`;return}si(e,{cat:null,pool:o,testLang:"as",iconHtml:`<span class="cat-svg">${Nt({id:"gk"})}</span>`,color:G(t),heroCat:l,heroTitle:p,title:`${l} — ${p}`,breadcrumb:[{href:q()?"/as/":"/",label:"Home"},{href:E("/exam-wise-mock-test"),label:d("mock.examwise.title")},{href:E(`/exam-wise-mock-test/${encodeURIComponent(t.id)}`),label:l},{label:p}],setInfo:{title:p,subject:l},blueprint:i,countOptions:[o.length],onStart:Ss})}async function Bo(e,t,a){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("mock.loading")}</p></div>`;const s=await Ko(t.id,a.id);return Zo(e,t,a,s)}const ta={gk:{sets:70,q:1750},math:{sets:30,q:750},science:{sets:15,q:375},reasoning:{sets:15,q:375},english:{sets:10,q:250},computer:{sets:10,q:250}};function zo(e,t,a){return CONFIG.USE_REMOTE?`${CONFIG.RAW_BASE}/${CONFIG.OWNER}/${CONFIG.REPO}/${CONFIG.BRANCH}/${CONFIG.PATHS.MOCKSETS}/${e}/${t}/set-${a}.json`:`${CONFIG.FALLBACK.MOCKSETS_BASE}${e}/${t}/set-${a}.json`}async function Fo(e,t,a){try{const s=await fetch(zo(e,t,a),{method:"HEAD",cache:"no-store"});return s.status===405||s.status===501?sa(await API.getMockSet(e,t,a)):s.ok}catch{return!1}}async function Oo(e,t){const a=e+"/"+t;if(Object.prototype.hasOwnProperty.call(u.mockSetCount,a))return u.mockSetCount[a];let s=0;for(let n=1;n<=Pe&&await Fo(e,t,n);n++)s++;return u.mockSetCount[a]=s,s}async function No(e){const a=(await Promise.all(Zt(e).map(o=>Oo(e.id,o.id)))).reduce((o,i)=>o+i,0),s=ta[e.id],n=s&&s.sets?Math.round(s.q/s.sets):25;return{sets:a,questions:a*n}}function Go(e){e.forEach(t=>{No(t).then(a=>{if(!a.sets)return;u.mockLiveCounts[t.id]=a;const s=document.querySelector(`.mv-card[data-mock-cat="${t.id}"]`),n=s&&s.querySelector(".mv-card-meta");n&&(n.textContent=`${a.sets} sets · ${a.questions} questions`),_o()}).catch(()=>{})})}function _o(){const e=u.categories.filter(i=>i.id!=="study-guides"&&i.id!=="articles");let t=0,a=0,s=!1;if(e.forEach(i=>{const l=u.mockLiveCounts[i.id];l&&(t+=l.sets,a+=l.questions,s=!0)}),!s)return;const n=b("#mock-stat-sets"),o=b("#mock-stat-questions");n&&(n.textContent=String(t)),o&&(o.textContent=String(a))}function Wo(){let e=0,t=0;return u.categories.forEach(a=>{const s=ta[a.id];s&&(e+=s.sets,t+=s.q)}),{sets:e,questions:t}}function At(e){if(e==null)return{en:"",as:""};if(typeof e=="string")return{en:e,as:""};const t=e.en||e.as||"",a=e.as&&e.as!==t?e.as:"";return{en:t,as:a}}function Ct(e){const t=e.color||O(e.catId),a=e.delay||0,s=e.as?`<span class="mt-tile-as">${c(e.as)}</span>`:"",n=e.meta?`<span class="mt-tile-meta">${e.meta}</span>`:"",o=e.iconHtml||Ae(e.id,e.catId);return`<a class="mt-tile reveal" href="${e.href}" style="--c:${t}" data-delay="${a}">
        <span class="mt-tile-ico">${o}</span>
        <span class="mt-tile-en">${c(e.en)}</span>
        ${s}
        ${n}
      </a>`}function aa(e){return`<div class="mt-topics-head">
        <h2>${c(e)} Mock Test</h2>
        <p>Choose a topic below to begin your timed mock test.</p>
      </div>`}function Uo(e,t){const a=O(e.id),s=e.name,n=typeof s=="string"?s:s&&s.en||"",o=typeof s=="string"?"":s&&s.as||"",i=ta[e.id],l=i?`${i.sets} sets · ${i.q} questions`:`${Re(e)} topics`;return`
      <a class="mv-card reveal" style="--c:${a}" data-delay="${t*50}" data-mock-cat="${e.id}" href="${E("/mock-test")}/${e.id}">
        <span class="mv-card-ico">${be(e.id)}</span>
        <span class="mv-card-body">
          <span class="mv-card-title">${c(n)}</span>
          ${o?`<span class="mv-card-as">${c(o)}</span>`:""}
          <span class="mv-card-meta">${l}</span>
        </span>
        <span class="mv-card-go" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg></span>
      </a>`}function Qo(){const e=ea();if(!e.length)return"";const t=e.map(a=>k(a.title,"en")).join(" · ");return`
      <a class="mv-promo reveal" href="${E("/exam-wise-mock-test")}">
        <span class="mv-promo-new"><span class="fnb-dot"></span>${u.uiLang==="as"?"নতুন":"NEW"}</span>
        <span class="mv-promo-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></span>
        <span class="mv-promo-body">
          <b>${c(d("mock.examwise.landingTitle"))}</b>
          <span>${c(d("mock.examwise.landingSub"))}</span>
          <span class="mv-promo-chips">${c(t)}</span>
        </span>
        <span class="mv-promo-go">${c(d("mock.examwise.landingCta"))}
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
        </span>
      </a>`}async function Yo(e){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("mock.loading")}</p></div>`,await de();const t=u.categories.filter(n=>n.id!=="study-guides"&&n.id!=="articles"),a=Wo(),s=Qo();e.innerHTML=`
      <section class="mv-landing">
        <div class="mv-hero">
          <span class="mv-badge"><span class="dot"></span>100% Free · English &amp; Assamese</span>
          <h1>${d("mock.title")} for Competitive Exams</h1>
          <p class="mv-hero-sub">Take timed mock tests designed exactly like the real exam to build speed, accuracy and confidence for ADRE 3.0, Assam Police, APSC, Gauhati High Court, SSC and Railway exams.</p>
          <div class="mv-stats">
            <div class="mv-stat"><b>100+</b><span>Subjects</span></div>
            <div class="mv-stat"><b id="mock-stat-sets">${a.sets}</b><span>Practice Sets</span></div>
            <div class="mv-stat"><b id="mock-stat-questions">${a.questions}</b><span>Questions</span></div>
            <div class="mv-stat"><b>100%</b><span>Free Forever</span></div>
          </div>
          <div class="mv-cta">
            <a class="mv-btn mv-btn-primary" href="#subjects">${c(d("mock.startMain"))}
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
            </a>
            <a class="mv-btn mv-btn-ghost" href="#exam-wise">${c(d("nav.examMock"))}</a>
          </div>
        </div>

        ${s?`<div class="mv-section" id="exam-wise">
          ${s}
        </div>`:""}

        <div class="mv-exams reveal">
          <div class="mv-exams-head">
            <h2>Which exams do these Mock Tests cover?</h2>
            <p class="mv-exams-as">এই মক টেষ্টবোৰে কোন কোন পৰীক্ষা সামৰি লয়?</p>
            <p class="mv-exams-sub">Timed mock tests built on the exact syllabus &amp; pattern of:<br>তলত দিয়া পৰীক্ষাসমূহৰ পাঠ্যক্ৰম আৰু আৰ্হি অনুসৰি প্ৰস্তুত কৰা সময়সীমা থকা মক টেষ্ট:</p>
          </div>
          <ul class="mv-exams-list">
            <li><b>Assam Police</b><span>অসম আৰক্ষী</span></li>
            <li><b>ADRE 3.0</b><span>ADRE 3.0</span></li>
            <li><b>APSC</b><span>এ পি এছ চি</span></li>
            <li><b>Gauhati High Court</b><span>গুৱাহাটী উচ্চ ন্যায়ালয়</span></li>
            <li><b>SSC</b><span>এছ এছ চি</span></li>
            <li><b>Railway (RRB)</b><span>ৰে'লৱে (RRB)</span></li>
            <li><b>DHS &amp; DME</b><span>ডি এইচ এছ আৰু ডি এম ই</span></li>
            <li><b>And many more...</b><span>আৰু অন্যান্য প্ৰতিযোগিতামূলক পৰীক্ষা</span></li>
          </ul>
        </div>

        <div class="mv-section" id="subjects">
          <div class="mv-head"><h2>${d("mock.pick")}</h2><p>${d("mock.pick.sub")}</p></div>
          <div class="mv-grid">
            ${t.map((n,o)=>Uo(n,o)).join("")}
          </div>
        </div>

        <div class="mv-section">
          <div class="mv-head"><h2>Why practise with axomexam?</h2><p>Everything you need to simulate the real exam</p></div>
          <div class="mv-features">
            <div class="mv-feature">
              <span class="mv-feature-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span>
              <b>Live Timer</b><p>Every test runs on a real exam-style countdown so you learn to manage your time.</p>
            </div>
            <div class="mv-feature">
              <span class="mv-feature-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/></svg></span>
              <b>Instant Scoring</b><p>Your score and accuracy are calculated the moment you submit the paper.</p>
            </div>
            <div class="mv-feature">
              <span class="mv-feature-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg></span>
              <b>Answer Review</b><p>See the correct answer and a clear explanation for every question you attempt.</p>
            </div>
            <div class="mv-feature">
              <span class="mv-feature-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg></span>
              <b>Bilingual</b><p>Practise in both English and Assamese — switch anytime during the test.</p>
            </div>
          </div>
        </div>

        <div class="mv-section">
          <div class="mv-head"><h2>How it works</h2><p>Three simple steps to test yourself</p></div>
          <div class="mv-steps">
            <div class="mv-step"><span class="mv-step-num">1</span><b>Pick a subject</b><p>Choose the subject and paper you want to practise from the grid above.</p></div>
            <div class="mv-step"><span class="mv-step-num">2</span><b>Attempt the test</b><p>Answer the questions within the live timer just like the real examination hall.</p></div>
            <div class="mv-step"><span class="mv-step-num">3</span><b>Review &amp; improve</b><p>Study the instant result and explanations, then reattempt to track your progress.</p></div>
          </div>
        </div>
      </section>`,H(),V(e,{name:"Mock Tests",noDefaults:!0,h2:"Timed Mock Tests for Assam Competitive Exams",info:"Each mock test on axomexam.in works like the real examination. A live timer runs while you attempt the questions, your score is calculated instantly, and every question is followed by a clear bilingual explanation. The sets are arranged subject-wise and paper-wise so you can practise exactly the section you are preparing for.",items:t.map(n=>({name:x(n.name),count:Re(n)})),tips:["Start with the subject you find hardest, so you have the most time to improve it.","Attempt one full set under the timer before checking any answer.","Maintain an error log of every wrong answer and revise it weekly.","Increase the number of questions gradually once your accuracy is stable."],faqs:[{q:"How does the online mock test work?",a:"Choose a subject, pick a paper and attempt the questions within the timer. Once you submit, you immediately see your score along with the correct answers and explanations."},{q:"Can I attempt the mock tests more than once?",a:"Yes. All mock tests are unlimited. You can reattempt any set as many times as you like at no cost."},{q:"Are the mock tests suitable for ADRE and Assam Police?",a:"Yes. The subjects and question patterns follow the syllabus of ADRE 3.0, Assam Police, APSC, Gauhati High Court, SSC and Railway recruitment exams."}]}),Go(t)}function As(e,t){const a=Zt(t);e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">Home</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}">Mock Test</a><span class="bc-sep">/</span>
          <span>${c(x(t.name))}</span>
        </nav>
        <h1>${c(x(t.name))}</h1>
        <p class="page-desc">Choose a paper to begin your timed mock test.</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        ${aa(x(t.name))}
        <div class="mt-tile-grid">
          ${a.map((n,o)=>{const i=At(n.name),l=(n.sections||[]).reduce((p,h)=>p+(h.topics||[]).length,0)||(n.topics||[]).length,r=l?`${l} ${l===1?"topic":"topics"}`:"Timed practice sets";return Ct({href:E(`/mock-test/${t.id}/${n.id}`),catId:t.id,id:n.id,en:i.en,as:i.as,meta:r,delay:o*40})}).join("")}
        </div>
      </section>`,H();const s=u.topicIndex.filter(n=>n.cat&&n.cat.id===t.id);V(e,{id:t.id,name:x(t.name)+" Mock Test",count:a.length,total:s.reduce((n,o)=>n+(o.nQuestions||0),0),h2:x(t.name)+" Mock Tests with Answers",items:a.map(n=>({name:x(n.name),count:0}))})}function Ni(e,t,a){const s=a.sections||[];e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">Home</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}">Mock Test</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}/${t.id}">${c(x(t.name))}</a><span class="bc-sep">/</span>
          <span>${c(x(a.name))}</span>
        </nav>
        <h1>${c(x(a.name))}</h1>
        <p class="page-desc">Choose a section to begin your test.</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        ${aa(x(a.name))}
        <div class="mt-tile-grid">
          ${s.map((n,o)=>{const i=At(n.name),l=(n.topics||[]).length;return Ct({href:E(`/mock-test/${t.id}/${a.id}/${n.id}`),catId:t.id,id:n.id,en:i.en,as:i.as,meta:`${l} ${l===1?"topic":"topics"}`,delay:o*50})}).join("")}
        </div>
      </section>`,H(),V(e,{id:a.id,name:x(a.name)+" Mock Test",count:s.length,h2:x(a.name)+" Mock Test - "+x(t.name),items:s.map(n=>({name:x(n.name),count:(n.topics||[]).length}))})}function Vo(e,t,a,s){const n=s.topics||[],o=E(`/mock-test/${t.id}/${a.id}/${s.id}/`);e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">Home</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}">Mock Test</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}/${t.id}">${c(x(t.name))}</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}/${t.id}/${a.id}">${c(x(a.name))}</a><span class="bc-sep">/</span>
          <span>${c(x(s.name))}</span>
        </nav>
        <h1>${c(x(s.name))}</h1>
        <p class="page-desc">${q()?"মক টেষ্ট আৰম্ভ কৰিবলৈ এটা বিষয় বাছি লওক।":"Select a topic to start your mock test."}</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        ${aa(x(s.name))}
        <div class="mt-tile-grid">
          ${n.map((i,l)=>{const r=At(i.name);return Ct({href:t.id==="gk"?o+"?topic="+encodeURIComponent(i.id):E(`/mock-test/${t.id}/start`),catId:t.id,id:i.id,en:r.en,as:r.as,meta:q()?"মক টেষ্ট দিয়ক":"Take Mock Test",delay:l*40})}).join("")}
        </div>
      </section>`,H(),V(e,{id:s.id,name:x(s.name)+" Mock Test",count:n.length,h2:x(s.name)+" Mock Test Questions",items:n.map(i=>({name:x(i.name),count:0}))})}function sa(e){return e?Array.isArray(e)?e.length>0:Array.isArray(e.questions)&&e.questions.length>0:!1}async function Ko(e,t){const a=e+"/"+t;if(u.mockSetCache[a])return u.mockSetCache[a];const s=[];for(let n=1;n<=Pe;n++){const o=await API.getMockSet(e,t,n);if(sa(o))s.push(n);else break}return u.mockSetCache[a]=s,s}function Cs(e){if(!e||typeof e!="object")return null;const t={en:B(e,"question","en"),as:B(e,"question","as")};if(!t.en&&!t.as)return null;const a={en:B(e,"answer","en"),as:B(e,"answer","as")},s=K(e,"en"),n=K(e,"as"),o=Array.isArray(e.options)?e.options:[];let i=[];if(s.length||n.length){const h=Math.max(s.length,n.length);for(let m=0;m<h;m++){const f=o[m];i.push({en:s[m]||"",as:n[m]||"",fig:f&&typeof f=="object"&&typeof f.fig=="string"?f.fig:""})}}let l=0;if(typeof e.correct=="string"){const m=e.correct.trim().toLowerCase().charCodeAt(0);m>=97&&m<=101&&(l=m-97)}else if(typeof e.a=="string"){const m=e.a.trim().toLowerCase().charCodeAt(0);m>=97&&m<=101&&(l=m-97)}else Number.isInteger(e.correct_index)?l=e.correct_index:Number.isInteger(e.correct)?l=e.correct:Number.isInteger(e.answer)&&(l=e.answer);let r=String(e.difficulty||"medium").toLowerCase().trim();r!=="easy"&&r!=="hard"&&(r="medium");const p={en:B(e,"explanation","en"),as:B(e,"explanation","as")};return{q:t,a,fig:typeof e.fig=="string"?e.fig:"",table:e.table||null,options:i.length>=2?i:null,correct:l,difficulty:r,explanation:{en:p.en,as:p.as}}}async function Jo(e,t,a){const s=await API.getMockSet(e.id,t.id,a);if(!sa(s))return null;const o=(Array.isArray(s)?s:Array.isArray(s.questions)?s.questions:[]).map(Cs).filter(Boolean);return o.length?{setNumber:a,title:s&&s.title||`Set ${a}`,subject:s&&s.subject||t&&t.name||"",questions:o}:null}function Gi(e){const t={easy:[],medium:[],hard:[]};return(e||[]).forEach(a=>{!a.options||a.options.length<2||(t[a.difficulty]=t[a.difficulty]||[],t[a.difficulty].push(a))}),t}function Xo(e,t){const a=t||u.uiLang;return e==="easy"?a==="as"?"সহজ":"Easy":e==="hard"?a==="as"?"কঠিন":"Hard":a==="as"?"মধ্যম":"Medium"}function Zo(e,t,a,s){const n=new Set(s),o=Math.max(ca,...s);if(e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">Home</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}">Mock Test</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}/${t.id}">${c(x(t.name))}</a><span class="bc-sep">/</span>
          <span>${c(x(a.name))}</span>
        </nav>
        <h1>${c(x(a.name))}</h1>
        <p class="page-desc">Pick a set to start your mock test.</p>
      </div>
      <section class="section" style="padding-bottom:40px;">
        <div class="set-grid">
          ${Array.from({length:o},(i,l)=>{const r=l+1;return n.has(r)?`
              <a class="set-card reveal" href="${E("/mock-test")}/${t.id}/${a.id}/set-${r}" style="--cat:${O(t.id)}" data-delay="${l*40}">
                <span class="set-card-head">
                  <span class="set-num">${String(r).padStart(2,"0")}</span>
                  <span class="set-status">Available</span>
                </span>
                <span class="set-name">Mock Test Set ${r}</span>
                <span class="set-meta">Full paper • Instant scoring</span>
                <span class="set-go">
                  <span>Start Test</span>
                  <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
                </span>
              </a>`:`
              <div class="set-card set-card-locked reveal" style="--cat:${O(t.id)}" data-delay="${l*40}">
                <span class="set-card-head">
                  <span class="set-num">${String(r).padStart(2,"0")}</span>
                  <span class="set-status set-status-locked">
                    <svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
                    Coming Soon
                  </span>
                </span>
                <span class="set-name">Mock Test Set ${r}</span>
                <span class="set-meta">Not published yet</span>
              </div>`}).join("")}
        </div>
      </section>`,t.id==="gk"&&a.sections?.length){const i=a.sections.filter(l=>l.topics?.length).map(l=>{const r=At(l.name);return Ct({href:E(`/mock-test/gk/${a.id}/${l.id}/`),catId:t.id,id:l.id,en:r.en,as:r.as,meta:q()?`${l.topics.length}টা বিষয়`:`${l.topics.length} topics`})});e.insertAdjacentHTML("beforeend",`<section class="section">
        <h2>${q()?"বিষয় অনুসৰি মক টেষ্ট":"Mock tests by topic"}</h2>
        <div class="mt-tile-grid">${i.join("")}</div></section>`)}H()}async function ei(e,t,a,s){e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("mock.loading")}</p></div>`;const n=await Jo(t,a,s);if(!n){e.innerHTML=`
        <div class="qa-empty" style="padding:60px 20px;">
          <div class="big"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/></svg></div>
          <p>Questions for Set ${s} have not been uploaded yet. Please check back soon.</p>
          <div style="margin-top:18px;">
            <a class="btn btn-outline" href="${E("/mock-test")}/${t.id}/${a.id}">← Back to Sets</a>
          </div>
        </div>`;return}const o=n.questions.filter(m=>m.options&&m.options.length>=2),i=o.length?o:n.questions,l=[10,15,20,25].filter(m=>m<=i.length);l.length||l.push(i.length);const r=l.includes(25)?25:l[l.length-1];u.mock={cat:t,subId:a.id,pool:i,configured:!1,count:r,testLang:t.id==="english"?"en":"as",setInfo:{setNumber:s,title:n.title,subject:x(a.name)}},e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          <a href="${q()?"/as/":"/"}">Home</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}">Mock Test</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}/${t.id}">${c(x(t.name))}</a><span class="bc-sep">/</span>
          <a href="${E("/mock-test")}/${t.id}/${a.id}">${c(x(a.name))}</a><span class="bc-sep">/</span>
          <span>${c(n.title)}</span>
        </nav>
        <h1>${c(n.title)} — ${c(x(a.name))}</h1>
        <p class="page-desc">Choose your language and start when ready.</p>
      </div>

      <div class="mt-setup">
        <div class="mt-hero" style="--cat:${O(t.id)}">
          <span class="mt-hero-icon">${be(t.id)}</span>
          <span style="min-width:0;">
            <span class="mt-hero-cat">${c(x(t.name))}</span>
            <span class="mt-hero-title">${c(n.title)} • ${c(x(a.name))}</span>
            <span class="mt-hero-chips">
              <span class="mt-chip">${u.mock.pool.length} ${d("mock.questions")}</span>
              <span class="mt-chip">অসমীয়া / English</span>
            </span>
          </span>
        </div>

        <div class="mt-block">
          <div class="mt-label">Question Language <span>প্ৰশ্নৰ ভাষা</span></div>
          <div class="mt-segmented">
            <button type="button" class="mt-seg-btn ${u.mock.testLang==="as"?"active":""}" data-mocklang="as">
              <span class="mt-seg-ico">অ</span> অসমীয়া (Assamese)
            </button>
            <button type="button" class="mt-seg-btn ${u.mock.testLang==="en"?"active":""}" data-mocklang="en">
              <span class="mt-seg-ico">A</span> English
            </button>
          </div>
        </div>

        <div class="mt-block">
          <div class="mt-label">Number of Questions <span>প্ৰশ্নৰ সংখ্যা</span></div>
          <div class="count-picker" id="set-count-picker" style="margin:0;">
            ${l.map(m=>`<button type="button" data-count="${m}" class="${m===r?"active":""}">${m}</button>`).join("")}
          </div>
        </div>

        <button class="btn mt-start" id="mock-begin-btn">${d("mock.begin")} →</button>

        <div class="mt-block">
          <div class="mt-label">Instructions <span>নিৰ্দেশনা</span></div>
          <ul class="mt-rules">
            <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>This is a timed test — a stopwatch tracks your total time.</li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/></svg>Choose the best answer. Results are graded instantly on submit.</li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/></svg>You can quit anytime — your current progress will be lost.</li>
          </ul>
        </div>
      </div>`,M("[data-mocklang]").forEach(m=>{m.addEventListener("click",()=>{M("[data-mocklang]").forEach(f=>f.classList.remove("active")),m.classList.add("active"),u.mock.testLang=m.dataset.mocklang})});let p=r;const h=b("#set-count-picker");h&&M("button",h).forEach(m=>{m.addEventListener("click",()=>{M("button",h).forEach(f=>f.classList.remove("active")),m.classList.add("active"),p=parseInt(m.dataset.count,10),u.mock.count=p})}),b("#mock-begin-btn").addEventListener("click",()=>{Fe({title:`Start ${n.title}?`,message:`You are about to start a ${p} question mock test in ${u.mock.testLang==="as"?"অসমীয়া":"English"}. Do you want to proceed?`,confirmText:"Start Test",cancelText:"Cancel",onConfirm:()=>Ss(p)})})}const ti=["0","1","2","3","4","5","6","7","8","9"];function Ee(e){return String(e).replace(/[0-9]/g,t=>ti[+t])}function ai(e){const t=e?e.sections.reduce((r,p)=>r+p.questions,0):100,a=e&&e.durationMinutes||120,s=e&&e.totalMarks||50,n=e&&e.marksPerQuestion||.5,o=e&&e.negativeMarking||0,i=Math.round(a/60*10)/10,l=o>0?ie("mock.examwise.bpMarkingVal",{m:n,neg:o}):ie("mock.examwise.bpMarkingNoNeg",{m:n});return{questions:t,time:ie("mock.examwise.bpTimeVal",{mins:a,hours:i}),marks:ie("mock.examwise.bpMarksVal",{n:s}),marking:l,rule1:ie("mock.examwise.bpRule1",{mins:a,hours:i}),rule2:ie("mock.examwise.bpRule2",{n:t,m:n,total:s}),rule3:o>0?ie("mock.examwise.bpRule3Neg",{neg:o}):d("mock.examwise.bpRule3"),asRule1:Tt("mock.examwise.bpRule1","as",{mins:Ee(a),hours:Ee(i)}),asRule2:Tt("mock.examwise.bpRule2","as",{n:Ee(t),m:Ee(n),total:Ee(s)}),asRule3:o>0?Tt("mock.examwise.bpRule3Neg","as",{neg:Ee(o)}):D("mock.examwise.bpRule3","as")}}function si(e,t){const a=t.pool||[],s=t.blueprint||null,n=ai(s),o=(t.countOptions||[10,15,20,25]).filter(m=>m<=a.length);o.length||o.push(a.length);const i=o.includes(25)?25:o[o.length-1],l=t.testLang||"as";u.mock={cat:t.cat||null,pool:a,configured:!1,count:i,testLang:l,blueprint:s,setInfo:t.setInfo||null},e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb">
          ${(t.breadcrumb||[]).map(m=>`${m.href?`<a href="${m.href}">${c(m.label)}</a><span class="bc-sep">/</span>`:`<span>${c(m.label)}</span>`}`).join("")}
        </nav>
        <h1>${c(t.title)}</h1>
        <p class="page-desc">${d("mock.examwise.setup.desc")}</p>
      </div>

      <div class="mt-setup">
        <div class="mt-hero" style="--cat:${t.color}">
          <span class="mt-hero-icon">${t.iconHtml}</span>
          <span style="min-width:0;">
            <span class="mt-hero-cat">${c(t.heroCat)}</span>
            <span class="mt-hero-title">${c(t.heroTitle)}</span>
            <span class="mt-hero-chips">
              <span class="mt-chip">${a.length} ${d("mock.questions")}</span>
              <span class="mt-chip">অসমীয়া / English</span>
            </span>
          </span>
        </div>

        <div class="mt-block mt-details">
          <div class="mt-label">${d("mock.examwise.details")} <span>পৰীক্ষাৰ বিৱৰণ</span></div>
          <div class="mt-detail-grid">
            ${s?"":`<span class="mt-detail"><span class="mt-detail-k">${d("mock.examwise.detailQuestions")}</span><b id="mt-count-val">${i}</b></span>`}
            <span class="mt-detail"><span class="mt-detail-k">${d("mock.examwise.detailLang")}</span><b id="mt-lang-val">${l==="as"?"অসমীয়া":"English"}</b></span>
            <span class="mt-detail"><span class="mt-detail-k">${d("mock.examwise.detailMode")}</span><b>${d("mock.examwise.modeTimed")}</b></span>
            ${s?`<span class="mt-detail"><span class="mt-detail-k">${d("mock.examwise.detailTime")}</span><b>${c(n.time)}</b></span>`:""}
            ${s?`<span class="mt-detail"><span class="mt-detail-k">${d("mock.examwise.detailMarks")}</span><b>${c(n.marks)}</b></span>`:""}
            <span class="mt-detail"><span class="mt-detail-k">${d("mock.examwise.detailMarking")}</span><b>${s?c(n.marking):d("mock.examwise.markingVal")}</b></span>
          </div>
        </div>

        ${s?"":`<div class="mt-block">
          <div class="mt-label">${d("mock.examwise.count")} <span>প্ৰশ্নৰ সংখ্যা</span></div>
          <div class="count-picker" id="set-count-picker" style="margin:0;">
            ${o.map(m=>`<button type="button" data-count="${m}" class="${m===i?"active":""}">${m}</button>`).join("")}
          </div>
        </div>`}

        <div class="mt-block">
          <div class="mt-label">${d("mock.examwise.lang")} <span>প্ৰশ্নৰ ভাষা</span></div>
          <div class="mt-segmented">
            <button type="button" class="mt-seg-btn ${l==="as"?"active":""}" data-mocklang="as">
              <span class="mt-seg-ico">অ</span> অসমীয়া (Assamese)
            </button>
            <button type="button" class="mt-seg-btn ${l==="en"?"active":""}" data-mocklang="en">
              <span class="mt-seg-ico">A</span> English
            </button>
          </div>
        </div>

        <div class="mt-ready">
          <span class="mt-ready-txt"><b>${d("mock.examwise.readyTitle")}</b><span>${d("mock.examwise.readySub")}</span></span>
          <button class="btn mt-start" id="mock-begin-btn">${d("mock.begin")} →</button>
        </div>
        <div class="mt-block">
          <div class="mt-label">${d("mock.examwise.instructions")} <span>নিৰ্দেশনা</span></div>
          <p class="mt-sub">${d("mock.examwise.instructionsSub")}</p>
          <ul class="mt-rules">
            <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg><span>${s?c(n.rule1):d("mock.examwise.rule1")}<span class="mt-rule-as" lang="as">${s?c(n.asRule1):D("mock.examwise.ruleAs1","as")}</span></span></li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/></svg><span>${s?c(n.rule2):d("mock.examwise.rule2")}<span class="mt-rule-as" lang="as">${s?c(n.asRule2):D("mock.examwise.ruleAs2","as")}</span></span></li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/></svg><span>${s?c(n.rule3):d("mock.examwise.rule3")}<span class="mt-rule-as" lang="as">${s?c(n.asRule3):D("mock.examwise.ruleAs3","as")}</span></span></li>
            ${s?`<li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 11 3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg><span>${d("mock.examwise.rule4")}<span class="mt-rule-as" lang="as">${D("mock.examwise.ruleAs4","as")}</span></span></li>`:""}
          </ul>
        </div>

      </div>`,M("[data-mocklang]").forEach(m=>{m.addEventListener("click",()=>{M("[data-mocklang]").forEach(v=>v.classList.remove("active")),m.classList.add("active"),u.mock.testLang=m.dataset.mocklang;const f=b("#mt-lang-val");f&&(f.textContent=m.dataset.mocklang==="as"?"অসমীয়া":"English")})});let r=i;const p=b("#set-count-picker");p&&M("button",p).forEach(m=>{m.addEventListener("click",()=>{M("button",p).forEach(v=>v.classList.remove("active")),m.classList.add("active"),r=parseInt(m.dataset.count,10),u.mock.count=r;const f=b("#mt-count-val");f&&(f.textContent=String(r))})});const h=b("#mock-begin-btn");h&&h.addEventListener("click",()=>{Fe({title:d("mock.examwise.confirm.title"),message:d("mock.examwise.confirm.msg").replace("{n}",r).replace("{lang}",u.mock.testLang==="as"?"অসমীয়া":"English"),confirmText:d("mock.begin"),cancelText:d("mock.examwise.confirm.cancel"),onConfirm:()=>t.onStart(r)})})}function Ss(e){if(!u.mock)return;const t=u.mock.pool.filter(n=>n.options&&n.options.length>=2),a=t.length?t:u.mock.pool,s=Math.min(e||a.length,a.length);u.mock=Object.assign(u.mock,{pool:Jt(a).slice(0,s),count:s,idx:0,answers:[],elapsedSec:0,started:!0,introPending:!0,timerId:null}),na()}async function Oe(e,t,a,s,n){const o=t.id==="gk"&&!!n,i=o&&q();e.innerHTML=`<div class="loader"><div class="spinner"></div><p>${d("mock.loading")}</p></div>`;const l=e.firstElementChild,r=await Eo(t,a,s,n);if(l!==e.firstElementChild)return;if(!r.length){e.innerHTML=`
        <div class="qa-empty" style="padding:60px 20px;">
          <div class="big"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/></svg></div>
          <p>${d("mock.noQuestions")}</p>
          <div style="margin-top:18px;"><a class="btn btn-outline" href="${E("/mock-test")}">← Choose Another Category</a></div>
        </div>`;return}const p=x(o?r[0].topicTitle:t.name),h=o?u.lang:t.id==="english"?"en":"as";u.mock={cat:t,subId:a||null,pool:r,configured:!1,count:0,testLang:h},o&&(u.mock.setInfo={title:p,subject:x(t.name)});const m=[10,20,50,100].filter(g=>g<=r.length);m.includes(r.length)||m.push(r.length),e.innerHTML=`
      <div class="page-head">
        <nav class="breadcrumb"><a href="${q()?"/as/":"/"}">Home</a><span class="bc-sep">/</span><a href="${E("/mock-test")}">Mock Test</a><span class="bc-sep">/</span><span>${c(x(t.name))}</span></nav>
        <h1>${o?c(p):d("mock.setup.title")}</h1>
        <p class="page-desc">${c(x(t.name))} • ${r.length} ${C("mock.questions")}</p>
        ${o?`<a href="${E(`/mock-test/gk/${a}/${s}/`)}">← ${i?"আন বিষয় বাছক":"Choose another topic"}</a>`:""}
      </div>

      <div class="setup-panel">
        <div class="sp-title">
          <span class="mock-ico" style="background:${O(t.id)};width:40px;height:40px;border-radius:11px;">${be(t.id)}</span>
          <b>${c(x(t.name))} Mock Test</b>
        </div>
        <p class="sp-sub">${i?"প্ৰশ্নৰ ভাষা আৰু সংখ্যা বাছি লওক।":"Configure your test settings below."}</p>
        <p style="margin-top:18px;font-weight:700;font-size:.9rem;">Select Question Language / প্ৰশ্নৰ ভাষা:</p>
        <div class="lang-switch" style="margin-top:8px; display:inline-flex; width:100%;">
          <button type="button" class="lang-btn ${u.mock.testLang==="as"?"active":""}" data-mocklang="as" style="flex:1; padding:10px; font-weight:700;">অসমীয়া (Assamese)</button>
          <button type="button" class="lang-btn ${u.mock.testLang==="en"?"active":""}" data-mocklang="en" style="flex:1; padding:10px; font-weight:700;">English</button>
        </div>

        <p style="margin-top:18px;font-weight:700;font-size:.9rem;">${d("mock.setup.count")} / প্ৰশ্নৰ সংখ্যা বাছনি কৰক:</p>
        <div class="count-picker" id="count-picker">
          ${m.map((g,y)=>`<button type="button" data-count="${g}" class="${y===0?"active":""}">${g}</button>`).join("")}
        </div>

        <button class="btn btn-begin" id="mock-begin-btn">${C("mock.begin")}</button>
        <div class="setup-note">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
          <span>${i?"সময় গণনা হ’ব। উত্তৰ জমা দিয়াৰ লগে লগে ফলাফল পাব।":"The timer tracks your total time. Submit the test to see your score."}</span>
        </div>
      </div>`,M("[data-mocklang]").forEach(g=>{g.addEventListener("click",()=>{M("[data-mocklang]").forEach(y=>y.classList.remove("active")),g.classList.add("active"),u.mock.testLang=g.dataset.mocklang})});const f=b("#count-picker");let v=m[0]||r.length;M("button",f).forEach(g=>{g.addEventListener("click",()=>{M("button",f).forEach(y=>y.classList.remove("active")),g.classList.add("active"),v=parseInt(g.dataset.count,10)})}),b("#mock-begin-btn").addEventListener("click",()=>{Fe({title:i?"মক টেষ্ট আৰম্ভ কৰিবনে?":"Start Mock Test?",message:i?`${u.mock.testLang==="as"?"অসমীয়াত":"ইংৰাজীত"} ${v}টা প্ৰশ্নৰ পৰীক্ষা আৰম্ভ কৰিবনে?`:`Start a ${v}-question test in ${u.mock.testLang==="as"?"অসমীয়া":"English"}?`,confirmText:i?"আৰম্ভ কৰক":"Start Test",cancelText:i?"বাতিল কৰক":"Cancel",onConfirm:()=>Es(v)})})}function Es(e){if(!u.mock)return;const t=Jt(u.mock.pool).slice(0,e);u.mock=Object.assign(u.mock,{pool:t,idx:0,answers:[],elapsedSec:0,started:!0,introPending:!0,timerId:null}),na()}function na(){const e=u.mock,t=e.pool[e.idx];if(!t)return xs(()=>qs());at(!0);const a=b("#app"),s=e.answers[e.idx]!==void 0,n=["A","B","C","D","E"],o=ge(t.q),i=t.options||[],l=Te(t),r=e.cat?x(e.cat.name):"",p=e.setInfo?`${c(r?r+" • ":"")}${c(e.setInfo.title)}`:c(r);a.innerHTML=`
      <div class="quiz-wrap">
        <div class="quiz-top">
          <span class="qt-cat">${p} • Question ${e.idx+1}/${e.pool.length}</span>
          <span class="quiz-timer" id="quiz-timer" title="Time Elapsed"><span id="quiz-timer-val">${St(e.elapsedSec)}</span></span>
          <button class="quiz-quit" id="quiz-quit-btn">${d("mock.quit")}</button>
        </div>
        <div class="quiz-progress"><span id="quiz-progress" style="width:${(e.idx/e.pool.length*100).toFixed(1)}%"></span></div>
        <div class="quiz-card">
          <div class="quiz-qno">Question ${e.idx+1}</div>
          <div class="quiz-qtext">${L(o)}</div>
          ${l}

          <div class="quiz-options" id="quiz-options">
            ${i.map((f,v)=>{const g=Ze(f),y=et(f);return`
              <button class="quiz-option${y?" quiz-option-fig":""}" data-opt="${v}" ${s?"disabled":""}>
                <span class="opt-key">${n[v]}</span>
                <span class="opt-main">${y?`<span class="opt-fig">${y}</span>`:""}${g?`<span class="opt-text">${L(g)}</span>`:""}</span>
              </button>`}).join("")}
          </div>

          <div class="quiz-feedback" id="quiz-feedback"></div>
          <button class="btn btn-primary quiz-next" id="quiz-next" type="button">
            ${e.idx+1===e.pool.length?"Final Submit":s?d("mock.next")+" →":d("mock.skip")+" →"}
          </button>
        </div>
      </div>`,Dt();const h=b(".quiz-card");h&&fe(h);const m=b("#quiz-options");m&&M(".quiz-option",m).forEach(f=>{f.addEventListener("click",()=>{if(e.answers[e.idx]!==void 0)return;const v=parseInt(f.dataset.opt,10);e.answers[e.idx]=v,M(".quiz-option",m).forEach(T=>{T.disabled=!0;const S=parseInt(T.dataset.opt,10);S===t.correct?T.classList.add("correct"):S===v&&T.classList.add("wrong"),S===v&&T.classList.add("selected")});const g=b("#quiz-feedback");g.classList.add(v===t.correct?"good":"bad"),g.style.display="block";const y=i[t.correct],w=y&&typeof y=="object"&&y.option?String(y.option):n[t.correct]||"",$=`${w?`<b>(${w})</b> `:""}${et(y)?`<span class="opt-fig fb-fig">${et(y)}</span>`:""}${Ze(y)?L(Ze(y)):""}`;g.innerHTML=v===t.correct?d("mock.revealCorrect"):`${d("mock.correctAnswer")}: ${$||w||""}`,fe(g);const A=b("#quiz-next");A&&(A.disabled=!1,A.textContent=e.idx+1===e.pool.length?"Final Submit":d("mock.next")+" →")})}),b("#quiz-next").addEventListener("click",()=>{e.idx++,e.idx>=e.pool.length?(yt(),xs(()=>qs())):na()}),b("#quiz-quit-btn").addEventListener("click",()=>{Fe({title:"Quit Mock Test?",message:"Are you sure you want to quit the mock test? Your current progress will be lost.",confirmText:"Yes, Quit",cancelText:"Resume Test",onConfirm:()=>ws()})}),e.introPending?(e.introPending=!1,ys(),ni(()=>{u.mock===e&&e.started&&!e.timerId&&Ms()})):(e.timerId||Ms(),ys())}function ni(e){const t=document.getElementById("mock-intro");t&&t.remove();const a=document.createElement("div");a.className="mock-intro",a.id="mock-intro",a.innerHTML=`
      <div class="mi-backdrop"></div>
      <div class="mi-stage">
        <div class="mi-ring">
          <svg viewBox="0 0 200 200" aria-hidden="true">
            <defs>
              <linearGradient id="mi-grad" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0" stop-color="#6366f1"></stop>
                <stop offset="1" stop-color="#22d3ee"></stop>
              </linearGradient>
            </defs>
            <circle class="mi-ring-bg" cx="100" cy="100" r="88"></circle>
            <circle class="mi-ring-fg" cx="100" cy="100" r="88"></circle>
          </svg>
          <div class="mi-core"><div class="mi-count" id="mi-count">3</div></div>
        </div>
        <div class="mi-text">
          <span class="mi-title">Test Started</span>
          <span class="mi-line"></span>
          <span class="mi-sub">All the best • শুভকামনা</span>
        </div>
      </div>`,document.body.appendChild(a);const s=a.querySelector(".mi-stage"),n=a.querySelector(".mi-ring-fg"),o=a.querySelector("#mi-count"),i=3,l=600;s&&s.style.setProperty("--ring-dur",l+"ms"),requestAnimationFrame(()=>{a.classList.add("in")});const r=m=>{o.textContent=String(m),o.classList.remove("tick"),o.offsetWidth,o.classList.add("tick"),n&&(n.classList.remove("fill"),n.getBoundingClientRect(),n.classList.add("fill"))};r(i);let p=i;const h=setInterval(()=>{if(p--,p>=0){r(p);return}clearInterval(h),a.classList.add("go"),o.outerHTML='<div class="mi-check" id="mi-count"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.2 4.2L19 7"/></svg></div>',setTimeout(()=>{a.classList.add("out"),setTimeout(()=>{a.remove(),e&&e()},520)},880)},l)}function Ms(){const e=u.mock,t=()=>{if(!e||!e.started||e.timerId===null)return;e.elapsedSec++;const a=b("#quiz-timer-val");a&&(a.textContent=St(e.elapsedSec))};e.timerId=setInterval(t,1e3)}function St(e){const t=Math.max(0,e);return`${String(Math.floor(t/60)).padStart(2,"0")}:${String(t%60).padStart(2,"0")}`}function oi(e){const t=q()?"/as/leaderboard/":"/leaderboard/";try{const a=window.AXOLeaderboard;if(a&&typeof a.resolveScope=="function"){const s=a.resolveScope(e.cat&&e.cat.id,e.subId);if(s){const n=s.split("/");return t+"?subject="+encodeURIComponent(n[0])+"&sub="+encodeURIComponent(n[1])}}}catch{}return t}function qs(){const e=u.mock;if(yt(),Xt(),at(!1),!e)return;let t=0,a=0,s=0;const n=e.pool.map((w,$)=>{const A=e.answers[$];let T=!1;return A===void 0?s++:A===w.correct?(T=!0,t++):a++,{q:w,a:A,ok:T}}),o=e.elapsedSec,i=e.pool.length?Math.round(t/e.pool.length*100):0,l=i>=80?"mock.result.msgExcellent":i>=55?"mock.result.msgGood":i>=35?"mock.result.msgAverage":"mock.result.msgPoor",r=oi(e),p=52.5,h=2*Math.PI*p,m=h*(1-i/100),f=b("#app");f.innerHTML=`
      <div class="result-wrap">
        <div class="result-panel">
          <div class="result-ring">
            <svg viewBox="0 0 120 120">
              <circle class="r-bg" cx="60" cy="60" r="${p}"></circle>
              <circle class="r-fg" cx="60" cy="60" r="${p}" stroke-dasharray="${h.toFixed(1)}" stroke-dashoffset="${h.toFixed(1)}"></circle>
            </svg>
            <div class="result-percent">${i}%</div>
          </div>
          <h2 style="font-size:1.25rem;">${d("mock.result.title")}</h2>
          ${e.setInfo?`<p style="font-size:.85rem; color:var(--ink-soft,#64748b); margin:2px 0 0;">${c(e.setInfo.title)}${e.setInfo.difficulty?" • "+Xo(e.setInfo.difficulty):""}</p>`:""}
          <p class="result-msg">${d(l)}</p>
          <div class="result-stats">
            <div class="rstat"><b>${t}</b><span>${d("mock.result.correct")}</span></div>
            <div class="rstat bad"><b>${a}</b><span>${d("mock.result.wrong")}</span></div>
            <div class="rstat skip"><b>${s}</b><span>${d("mock.result.skipped")}</span></div>
            <div class="rstat"><b>${St(o)}</b><span>Total Time Taken</span></div>
          </div>
          <a class="result-sn-cta" href="${u.lang==="as"?"/as/short-notes":"/short-notes"}" data-axo-full-load>
            <span class="rsn-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/><path d="M8 7h8M8 11h5"/></svg></span>
            <span class="rsn-body"><b>${d("mock.result.shortNotes")}</b><span>${d("mock.result.shortNotesSub")}</span></span>
            <span class="rsn-arrow" aria-hidden="true">→</span>
          </a>
          <div class="result-actions">
            <a class="btn btn-accent" href="${r}">🏆 ${d("mock.result.leaderboard")}</a>
            <button class="btn btn-outline" id="mock-share-btn">${ii()} ${d("mock.result.share")}</button>
            <button class="btn btn-outline" id="mock-retry">${d("mock.result.retry")}</button>
            <a class="btn btn-outline" href="${E("/mock-test")}">${d("mock.result.changeCat")}</a>
            <button class="btn btn-outline" id="mock-review-toggle">${d("mock.result.review")}</button>
            <a class="btn btn-outline" href="${E("/mock-test")}">${d("mock.result.exit")}</a>
          </div>
        </div>
        <div class="review-list" id="review-list" hidden>
          ${n.map((w,$)=>{const A=w.q,T=w.a===void 0?`<span class="rv-badge" style="background:#f1f5f9;color:#64748b;">${d("mock.result.skipped")}</span>`:`<span class="rv-badge ${w.ok?"good":"bad"}">${w.ok?"✓ "+d("mock.result.correct"):"✕ "+d("mock.result.wrong")}</span>`,S=A.options||[],P=Q=>{if(!S[Q])return"";const we=String.fromCharCode(65+Q),ne=et(S[Q]),ue=Ze(S[Q]);return`<b>(${we})</b> ${ne?`<span class="rv-fig">${ne}</span>`:""}${ue?L(ue):ne?"":"(No text)"}`};let j="";w.a!==void 0&&S.length?(j=`<div class="rv-ans"><b>${d("mock.answer")}:</b> ${P(w.a)}</div>`,w.ok||(j+=`<div class="rv-ans correct-line"><b>${d("mock.correctAnswer")}:</b> ${P(A.correct)}</div>`)):S.length&&(j=`<div class="rv-ans correct-line"><b>${d("mock.correctAnswer")}:</b> ${P(A.correct)}</div>`);const z=ge(A.explanation),R=u.mock&&u.mock.testLang==="as"?"ব্যাখ্যা":"Explanation",N=z?`<div class="rv-exp"><b>${R}:</b> ${L(z)}</div>`:"";return`
              <div class="review-item">
                <div class="rv-q">Q${$+1}. ${L(ge(A.q))}</div>
                ${Te(A)}
                ${T}
                ${j}
                ${N}
              </div>`}).join("")}
        </div>
      </div>`,Dt();const v=b("#review-list");v&&fe(v),requestAnimationFrame(()=>{const w=b(".result-ring .r-fg");w&&(w.style.strokeDashoffset=m.toFixed(1))}),b("#mock-retry").addEventListener("click",()=>Es(e.pool.length));const g=b("#mock-share-btn");g&&g.addEventListener("click",Rs);const y=b("#mock-review-toggle");y.addEventListener("click",()=>{const w=b("#review-list"),$=w.hidden;w.hidden=!$,y.textContent=d($?"mock.result.hideReview":"mock.result.review")}),e.timerId&&(clearInterval(e.timerId),e.timerId=null)}const oa="https://axomexam.in";function ii(){return'<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-3px;"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.59 13.51 6.83 3.98"/><path d="m15.41 6.51-6.82 3.98"/></svg>'}function Ps(){return'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>'}function ri(){return'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>'}function li(){return'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/></svg>'}function ci(){return'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>'}function di(){return'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.59 13.51 6.83 3.98"/><path d="m15.41 6.51-6.82 3.98"/></svg>'}function pi(){return'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>'}function ui(){return'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>'}function mi(){return'<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-3px;"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></svg>'}function Ts(){return'<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>'}function hi(){return'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>'}function fi(){const e=u.mock;if(!e)return null;let t=0,a=0,s=0;e.pool.forEach((h,m)=>{const f=e.answers[m];f===void 0?s++:f===h.correct?t++:a++});const n=e.pool.length?Math.round(t/e.pool.length*100):0,o=n>=80?"mock.result.msgExcellent":n>=55?"mock.result.msgGood":n>=35?"mock.result.msgAverage":"mock.result.msgPoor",i=/^\/(?:as\/)?(?:exam-wise-)?mock-test(?:\/|$)/.test(location.pathname)?location.pathname.replace(/\/index\.html$/,""):E("/mock-test"),l=e.setInfo&&e.setInfo.title?e.setInfo.title:"",r=e.setInfo&&e.setInfo.subject?e.setInfo.subject:x(e.cat&&e.cat.name),p=l?r?r+" • "+l:l:x(e.cat&&e.cat.name)+" Mock Test";return{correct:t,wrong:a,skipped:s,pct:n,msgKey:o,url:oa+i,title:p,time:St(e.elapsedSec),count:e.pool.length}}function gi(e){return d("share.text").replace("{p}",String(e.pct)).replace("{t}",e.title).replace("{url}",e.url).replace("{site}",oa)}function bi(e){const t=String(e).split(","),a=t[0].match(/:(.*?);/),s=a?a[1]:"image/png",n=atob(t[1]),o=new Uint8Array(n.length);for(let i=0;i<n.length;i++)o[i]=n.charCodeAt(i);return new Blob([o],{type:s})}function Ls(e,t,a,s,n,o){const i=Math.min(o,s/2,n/2);e.beginPath(),e.moveTo(t+i,a),e.arcTo(t+s,a,t+s,a+n,i),e.arcTo(t+s,a+n,t,a+n,i),e.arcTo(t,a+n,t,a,i),e.arcTo(t,a,t+s,a,i),e.closePath()}function vi(){const s="'Plus Jakarta Sans','Inter',Arial,sans-serif",n=document.createElement("canvas");n.width=372,n.height=68;const o=n.getContext("2d");return o.scale(2,2),o.fillStyle="rgba(255,255,255,0.18)",Ls(o,0,0,34,34,9),o.fill(),o.fillStyle="#ffffff",o.textAlign="center",o.textBaseline="middle",o.font="900 18px "+s,o.fillText("A",17,17),o.textAlign="left",o.font="800 21px "+s,o.fillText("axomexam.in",46,17),n.toDataURL("image/png")}function xi(e){const n="'Plus Jakarta Sans','Inter',Arial,sans-serif",o=document.createElement("canvas").getContext("2d");o.font="800 11px "+n;const i=Math.ceil(o.measureText(e).width+32),l=document.createElement("canvas");l.width=i*2,l.height=56;const r=l.getContext("2d");return r.scale(2,2),r.fillStyle="rgba(255,255,255,0.16)",Ls(r,.5,.5,i-1,27,99),r.fill(),r.strokeStyle="rgba(255,255,255,0.28)",r.lineWidth=1,r.stroke(),r.fillStyle="#ffffff",r.textAlign="center",r.textBaseline="middle",r.font="800 11px "+n,r.fillText(e,i/2,28/2),l.toDataURL("image/png")}async function yi(e,t,a){try{await document.fonts.ready}catch{}const s=52.5,n=2*Math.PI*s,o=n*(1-Math.max(0,Math.min(100,e.pct))/100),i=(String(t||"").trim().charAt(0)||"A").toUpperCase(),l="font-family:'Plus Jakarta Sans','Inter',Arial,sans-serif",r=vi(),p=xi(d("share.reportBadge")),h=a?'<img src="'+a+'" alt="" />':'<svg viewBox="0 0 84 84" width="84" height="84" aria-hidden="true"><text x="42" y="56.5" text-anchor="middle" fill="#ffffff" font-size="40" font-weight="800" style="'+l+'">'+c(i)+"</text></svg>",m=[{v:e.correct,l:d("mock.result.correct")},{v:e.wrong,l:d("mock.result.wrong")},{v:e.skipped,l:d("mock.result.skipped")},{v:e.time,l:d("mock.result.time")}],f=document.createElement("div");f.className="report-card",f.innerHTML='<div class="rc-top"><div class="rc-brand"><img src="'+r+'" alt="" /></div><div class="rc-badge"><img src="'+p+'" alt="" /></div></div><div class="rc-user"><div class="rc-avatar'+(a?" has-photo":"")+'">'+h+'</div><div><div class="rc-name">'+c(t)+'</div><div class="rc-test">'+c(e.title)+'</div></div></div><div class="rc-score-row"><div class="rc-ring"><svg class="rc-ring-arc" viewBox="0 0 120 120"><circle class="rc-r-bg" cx="60" cy="60" r="'+s+'"></circle><circle class="rc-r-fg" cx="60" cy="60" r="'+s+'" stroke-dasharray="'+n.toFixed(1)+'" stroke-dashoffset="'+o.toFixed(1)+'"></circle></svg><svg class="rc-ring-label" viewBox="0 0 120 120" aria-hidden="true"><text x="60" y="71" text-anchor="middle" fill="#ffffff" font-size="32" font-weight="800" style="'+l+'">'+e.pct+'%</text><text x="60" y="88" text-anchor="middle" fill="#ffffff" fill-opacity="0.85" font-size="9" font-weight="700" style="'+l+'">'+c(d("share.score"))+'</text></svg></div><div class="rc-msg"><div class="rc-msg-title">'+c(d(e.msgKey))+'</div><div class="rc-msg-sub">'+c(e.correct+" "+d("mock.result.correct")+"  •  "+e.wrong+" "+d("mock.result.wrong")+"  •  "+e.skipped+" "+d("mock.result.skipped"))+'</div></div></div><div class="rc-stats">'+m.map(function(g){return'<div class="rc-stat"><b>'+c(String(g.v))+"</b><span>"+c(g.l)+"</span></div>"}).join("")+'</div><div class="rc-challenge"><div class="rc-challenge-ico">'+hi()+'</div><div><div class="rc-challenge-title">'+c(d("share.challenge"))+'</div><div class="rc-challenge-link">'+c(e.url)+'</div></div></div><div class="rc-foot"><div class="rc-foot-line">'+c(d("share.cardLine1").replace("{p}",String(e.pct)).replace("{t}",e.title).replace("{site}",oa+"/"))+'</div><div class="rc-foot-line rc-foot-link">'+c(e.url)+"</div></div>";const v=document.createElement("div");v.className="report-card-holder",v.appendChild(f),document.body.appendChild(v);try{if(await ma(),!window.html2canvas)throw new Error("html2canvas unavailable");return(await window.html2canvas(f,{scale:2,useCORS:!0,logging:!1,backgroundColor:"#4f46e5"})).toDataURL("image/png")}finally{v.remove()}}function Me(e,t){const a=document.createElement("a");a.href=e,a.download=t,document.body.appendChild(a),a.click(),a.remove()}async function Ne(e,t){if(navigator.canShare&&navigator.canShare({files:[e]}))try{return await navigator.share({files:[e],text:t,title:"axomexam Result"}),!0}catch(a){if(a&&a.name==="AbortError")return!0}return!1}async function Is(e){try{await navigator.clipboard.writeText(e),Y(d("share.linkCopied"))}catch{const a=document.createElement("textarea");a.value=e,document.body.appendChild(a),a.select();try{document.execCommand("copy"),Y(d("share.linkCopied"))}catch{}a.remove()}}function Rs(){const e=fi();if(!e)return;const t=b("#share-modal");t&&t.remove();const a=document.createElement("div");a.id="share-modal",a.className="read-modal share-modal",a.innerHTML='<div class="read-modal-backdrop"></div><div class="read-modal-box" role="dialog" aria-modal="true"><div class="read-modal-head"><div class="read-modal-titles"><span class="read-modal-title" id="share-modal-title">'+c(d("share.title"))+'</span><span class="read-modal-sub" id="share-modal-sub">'+c(d("share.subtitle"))+'</span></div><button class="read-close" id="share-close" type="button" aria-label="Close">✕</button></div><div class="read-modal-body" id="share-body"><form class="share-form" id="share-form" novalidate><div><label for="share-name">'+c(d("share.nameLabel"))+'</label><input type="text" id="share-name" maxlength="40" autocomplete="name" placeholder="'+c(d("share.namePlaceholder"))+'" /></div><div><label>'+c(d("share.photoLabel"))+'</label><div class="share-photo-row"><div class="share-photo-preview" id="share-photo-preview">'+Ts()+'</div><div class="share-photo-actions"><label class="share-file-btn" for="share-photo-input">'+mi()+" "+c(d("share.photoChoose"))+'</label><input type="file" id="share-photo-input" accept="image/*" hidden /><button type="button" class="share-photo-remove" id="share-photo-remove" hidden>'+c(d("share.photoRemove"))+'</button></div></div></div><div style="display:flex; gap:10px; margin-top:6px;"><button type="button" class="btn btn-outline" id="share-cancel">'+c(d("share.cancel"))+'</button><button type="submit" class="btn btn-primary" id="share-generate">'+c(d("share.generate"))+"</button></div></form></div></div>",document.body.appendChild(a);let s="";const n=()=>a.remove();b("#share-close",a).addEventListener("click",n),b(".read-modal-backdrop",a).addEventListener("click",n),b("#share-cancel",a).addEventListener("click",n);const o=b("#share-photo-input",a),i=b("#share-photo-preview",a),l=b("#share-photo-remove",a);o.addEventListener("change",()=>{const r=o.files&&o.files[0];if(!r)return;const p=new FileReader;p.onload=()=>{s=String(p.result||""),i.innerHTML='<img src="'+s+'" alt="" />',l.hidden=!1},p.readAsDataURL(r)}),l.addEventListener("click",()=>{s="",o.value="",i.innerHTML=Ts(),l.hidden=!0}),b("#share-form",a).addEventListener("submit",async r=>{r.preventDefault();const p=b("#share-name",a),h=(p.value||"").trim();if(!h){Y(d("share.nameRequired")),p.focus();return}const m=b("#share-generate",a);m.disabled=!0,m.textContent=d("share.generating");let f="";try{f=await yi(e,h,s)}catch(v){console.error("Report card generation failed:",v),m.disabled=!1,m.textContent=d("share.generate"),Y(d("share.error"));return}wi(a,{S:e,name:h,dataUrl:f})})}function wi(e,t){const a=t.S,s=t.dataUrl,n=gi(a),o="axomexam-report-"+a.pct+"percent.png",i=b("#share-body",e);if(!i)return;const l=(v,g,y,w)=>'<button type="button" class="share-target '+v+'" data-share="'+g+'">'+w+"<span>"+c(d(y))+"</span></button>";i.innerHTML='<img class="share-preview-img" src="'+s+'" alt="'+c(d("share.previewTitle"))+'" /><div class="share-targets">'+l("wa","whatsapp","share.whatsapp",Ps())+l("fb","facebook","share.facebook",ri())+l("tg","telegram","share.telegram",li())+l("tw","twitter","share.twitter",ci())+l("more","more","share.more",di())+l("dl","dl","share.download",pi())+l("copy","copy","share.copy",ui())+'</div><button type="button" class="btn btn-outline" id="share-back" style="width:100%;">← '+c(d("share.back"))+"</button>";const r=b("#share-modal-title",e);r&&(r.textContent=d("share.previewTitle"));const p=b("#share-modal-sub",e);p&&(p.textContent=d("share.shareNow"));const h=bi(s);let m=h;try{m=new File([h],o,{type:"image/png"})}catch{m=h}const f=!!(navigator.canShare&&navigator.canShare({files:[m]}));b("#share-back",e).addEventListener("click",()=>{e.remove(),Rs()}),M("[data-share]",e).forEach(v=>{v.addEventListener("click",async()=>{const g=v.dataset.share,y=encodeURIComponent;if(g==="whatsapp"){if(f&&await Ne(m,n))return;Me(s,o),Y(d("share.imageSaved")),window.open("https://wa.me/?text="+y(n),"_blank")}else if(g==="facebook"){if(f&&await Ne(m,n))return;Me(s,o),Y(d("share.imageSaved")),window.open("https://www.facebook.com/sharer/sharer.php?u="+y(a.url)+"&quote="+y(n),"_blank")}else if(g==="telegram"){if(f&&await Ne(m,n))return;Me(s,o),Y(d("share.imageSaved")),window.open("https://t.me/share/url?url="+y(a.url)+"&text="+y(n),"_blank")}else if(g==="twitter"){if(f&&await Ne(m,n))return;Me(s,o),Y(d("share.imageSaved")),window.open("https://twitter.com/intent/tweet?url="+y(a.url)+"&text="+y(n),"_blank")}else if(g==="more"){if(f&&await Ne(m,n))return;Me(s,o),await Is(n)}else g==="dl"?(Me(s,o),Y(d("share.downloaded"))):g==="copy"&&await Is(n)})})}function ki(e){const t={id:"trending",name:{en:"Trending",as:"জনপ্ৰিয়"},color:"#f97316",icon:"↗"};e.forEach(a=>{if(!a||!a.id)return;const s=`trending/${a.id}`,n={path:s,cat:t,sub:null,section:null,topic:a,title:a.title||a.name,desc:a.description,tags:a.tags||[],nQuestions:(a.questions||[]).length,pdf:a.pdf||null,popularity:Number(a.popularity)||0,extra:!0};u.topicMap[s]=n,u.topicIndex.push(n)})}function $i(){const e="[data-lang],[data-ebklang],[data-exlang],[data-calang]";document.addEventListener("click",t=>{const a=t.target.closest(e);if(!a||a.tagName!=="BUTTON")return;const s=a.getAttribute("data-lang")||a.getAttribute("data-ebklang")||a.getAttribute("data-exlang")||a.getAttribute("data-calang");if(s!=="en"&&s!=="as")return;const n=q();s==="as"&&n||s==="en"&&!n||document.querySelector(`link[rel="alternate"][hreflang="${s}"]`)&&(t.preventDefault(),t.stopPropagation(),window.location.href=it(ot()+window.location.search+window.location.hash))},!0)}function Ai(){document.addEventListener("click",e=>{const t=e.target.closest("a");if(!t||t.closest(".desktop-lang-toggle")||t.classList.contains("lang-link")||t.hasAttribute("hreflang"))return;const a=t.getAttribute("href");if(!a)return;const s=u.lang==="as"&&/^\/previous-year(?:\/|$)/.test(a)?"/as"+a:E(a);if(!t.hasAttribute("data-axo-full-load")&&!/^\/as\/short-notes(\/|$)|^\/short-notes(\/|$)/.test(s)&&!/^\/as\/download-app(\/|$)|^\/download-app(\/|$)/.test(s)&&!s.startsWith("/topic/")){if(s.startsWith("#")){const n=s.slice(1);n&&(e.preventDefault(),ct(n,!0));return}if(s.startsWith("/")&&!s.startsWith("//")&&!t.hasAttribute("download")&&t.target!=="_blank"){e.preventDefault();const n=s.indexOf("#");if(n>-1){const o=s.slice(0,n),i=s.slice(n+1),l=window.location.pathname.replace(/\/index\.html$/,"");if(o===l||o===l+"/"||o.replace(/\/$/,"")===l.replace(/\/$/,"")){ct(i,!0);return}lt(o),setTimeout(()=>ct(i,!0),0);return}lt(s)}}})}window.AXOApp={t:e=>d(e),tc:e=>C(e),uiLang:()=>u.uiLang,contentLang:()=>u.lang,mock:()=>u.mock};async function Ci(){Ea();const e=b("#preloader");u.lang=q()?"as":"en";try{const n=localStorage.getItem("axomexam-ui-lang");n?u.uiLang=n:u.uiLang=u.lang}catch{u.uiLang=u.lang}document.body.setAttribute("data-lang",u.lang),document.body.setAttribute("data-ui-lang",u.uiLang),tt(),ji(),dn();const[t,a,s]=await Promise.all([API.getCategories().catch(n=>(console.error("Failed to load categories:",n),null)),API.getCounts().catch(()=>null),API.getTrendingTopics().catch(n=>(console.error("Failed to load extra trending topics:",n),null))]);t&&Object.assign(u,un(t)),a&&mn(a),s&&ki(s),u.categories.length?(u.ready=!0,st(),nt(),On(),pn(),$i(),Ai(),window.addEventListener("popstate",()=>{Ea(),!Mo()&&(st(),nt(),pt())}),pt(),Be(),uo()):b("#app").innerHTML=`<div class="loader"><p>${d("load.error")}</p></div>`,e&&setTimeout(()=>e.classList.add("done"),350)}function Ds(){const e=b("#app");if(!e)return;const t=typeof I18N<"u"&&I18N.en&&I18N.en["desc.readMore"]||"Read More",a=typeof I18N<"u"&&I18N.en&&I18N.en["desc.readLess"]||"Show Less";e.querySelectorAll(".page-desc").forEach(s=>{if(s.dataset.enhanced==="1")return;s.dataset.enhanced="1";const n=s.textContent||"";if(!n.includes(`
`))return;const o=n.split(`
`).map(v=>v.trim()).filter(Boolean);let i="",l=!1;o.forEach(v=>{const g=v.match(/^[•\-*]\s*(.*)$/);g?(l||(i+="<ul>",l=!0),i+="<li>"+c(g[1])+"</li>"):(l&&(i+="</ul>",l=!1),i+="<p>"+c(v)+"</p>")}),l&&(i+="</ul>");const r=document.createElement("div");r.className="page-desc desc-expandable",r.dataset.enhanced="1",r.innerHTML='<div class="desc-inner">'+i+"</div>",s.replaceWith(r);const p=r.querySelector(".desc-inner"),h=parseFloat(getComputedStyle(p).lineHeight)||24,m=Math.round(h*3.2);if(p.scrollHeight<=m)return;p.style.setProperty("--desc-max",m+"px"),r.classList.add("is-collapsed");const f=document.createElement("button");f.type="button",f.className="desc-toggle",f.setAttribute("aria-expanded","false"),f.innerHTML=t+'<svg class="desc-chev" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',f.addEventListener("click",()=>{const v=r.classList.toggle("is-collapsed");p.style.maxHeight="",f.innerHTML=(v?t:a)+'<svg class="desc-chev" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',f.setAttribute("aria-expanded",v?"false":"true")}),r.appendChild(f)})}function Si(){const e=b("#app");if(!e)return;Ds(),new MutationObserver(()=>Ds()).observe(e,{childList:!0,subtree:!0})}function Ei(){const e=b("#hamburger");if(!e)return;e.addEventListener("click",()=>{const s=b("#mobile-menu");s&&s.classList.contains("open")?He():Oa()});const t=b("#mobile-backdrop");t&&t.addEventListener("click",He);const a=b("#mobile-close");a&&a.addEventListener("click",He),document.addEventListener("keydown",s=>{if(s.key==="Escape"){He();const n=b("#search-results");n&&(n.hidden=!0)}})}function Mi(e){const t=M("#tabbar .tab-item");let a="home";e[0]==="mock-test"||e[0]==="exam-wise-mock-test"?a="mock":e[0]==="categories"||e[0]==="category"||e[0]==="topic"?a="categories":e[0]==="exams"?a="exams":e[0]==="search"?a="search":e[0]&&e[0]!==""&&(a=""),t.forEach(s=>s.classList.toggle("active",s.dataset.tab===a))}function qi(){const e=b("#tab-menu");e&&e.addEventListener("click",()=>Oa())}function Hs(e){const a=e==="dark"?`
      <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:block;">
        <circle cx="12" cy="12" r="5"></circle>
        <line x1="12" y1="12" x2="12" y2="3"></line>
        <line x1="12" y1="21" x2="12" y2="23"></line>
        <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line>
        <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line>
        <line x1="1" y1="12" x2="3" y2="12"></line>
        <line x1="21" y1="12" x2="23" y2="12"></line>
        <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line>
        <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>
      </svg>
    `:`
      <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:block;">
        <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>
      </svg>
    `;M(".theme-toggle").forEach(s=>{s.innerHTML=a})}const Pi=[{title:{en:"New Short Notes: Delhi Sultanate and Mughal Empire",as:"নতুন চমু টোকা: দিল্লী চুলতানী আৰু মোগল সাম্ৰাজ্য"},desc:{en:"Two new one-page notes cover the five Sultanate dynasties and the six great Mughals, with the battles, revenue terms and buildings the papers ask about. Both are bilingual.",as:"দুইখন নতুন এক-পৃষ্ঠাৰ টোকাত চুলতানীৰ পাঁচ ৰাজবংশ আৰু মোগলৰ ছয়গৰাকী প্ৰধান শাসক, লগতে পৰীক্ষাত সোধা যুদ্ধ, ৰাজহৰ পৰিভাষা আৰু অট্টালিকাসমূহ সন্নিবিষ্ট। দুয়োখন দ্বিভাষিক।"},href:"/short-notes/"},{title:{en:"Free DHS & DME Technical Grade III book is live",as:"বিনামূলীয়া DHS আৰু DME কাৰিকৰী তৃতীয় শ্ৰেণীৰ পৰীক্ষা-বহী উপলব্ধ"},desc:{en:"Complete technical science and reasoning notes, topic-wise questions with bilingual answers, and free mock tests — in English and Assamese.",as:"সম্পূৰ্ণ কাৰিকৰী বিজ্ঞান আৰু যুক্তিৰ টোকা, দ্বিভাষিক উত্তৰৰ সৈতে বিষয়ভিত্তিক প্ৰশ্ন, আৰু বিনামূলীয়া মক টেষ্ট — ইংৰাজী আৰু অসমীয়া দুয়োতেই।"},href:"/exams/dhs-dme-technical/"},{title:{en:"RRB NTPC full guide free book is live",as:"RRB NTPC সম্পূৰ্ণ গাইডৰ বিনামূলীয়া কিতাপ উপলব্ধ"},desc:{en:"Mathematics, Reasoning and General Awareness — complete topic-wise questions with bilingual answers and explanations.",as:"গণিত, যুক্তি আৰু সাধাৰণ জ্ঞান — দ্বিভাষিক উত্তৰ আৰু ব্যাখ্যাৰ সৈতে সম্পূৰ্ণ বিষয়ভিত্তিক প্ৰশ্ন।"},href:"/exams/rrb-ntpc/"},{title:{en:"Exam-wise free mock tests are live — test now",as:"পৰীক্ষা-ভিত্তিক বিনামূলীয়া মক টেষ্ট উপলব্ধ — এতিয়াই পৰীক্ষা দিয়ক"},desc:{en:"Full-paper timed mock tests for Assam Police, ADRE Grade III & IV and DHS & DME, with bilingual questions and instant scoring.",as:"অসম আৰক্ষী, ADRE তৃতীয় আৰু চতুৰ্থ শ্ৰেণী আৰু DHS আৰু DME-ৰ বাবে সম্পূৰ্ণ প্ৰশ্নকাকতৰ সময়বদ্ধ মক টেষ্ট, দ্বিভাষিক প্ৰশ্ন আৰু তৎক্ষণাত ফলাফলসহ।"},href:"/exam-wise-mock-test/"},{title:{en:"ADRE 3.0 Grade III exam book is live",as:"ADRE 3.0 তৃতীয় শ্ৰেণীৰ পৰীক্ষা-বহী উপলব্ধ"},desc:{en:"Complete syllabus, chapter notes and bilingual practice sets.",as:"সম্পূৰ্ণ পাঠ্যক্ৰম, অধ্যায় টোকা আৰু দ্বিভাষিক অনুশীলন সংহতি।"},href:"/exams/adre-grade-3/"},{title:{en:"ADRE 3.0 Grade IV exam book is live",as:"ADRE 3.0 চতুৰ্থ শ্ৰেণীৰ পৰীক্ষা-বহী উপলব্ধ"},desc:{en:"Subject-wise questions with answers and explanations.",as:"উত্তৰ আৰু ব্যাখ্যাৰ সৈতে বিষয়ভিত্তিক প্ৰশ্ন।"},href:"/exams/adre-grade-4/"},{title:{en:"Assam Police exam book is live",as:"অসম আৰক্ষী পৰীক্ষা-বহী উপলব্ধ"},desc:{en:"Constable (AB & UB) syllabus, notes and practice sets.",as:"কনিষ্টবল (AB আৰু UB) পাঠ্যক্ৰম, টোকা আৰু অনুশীলন সংহতি।"},href:"/exams/assam-police/"}],Ti={label:{en:"Notifications",as:"জাননী"},count:{en:e=>`${e} new`,as:e=>`${e} টা নতুন`},allRead:{en:"You're all caught up",as:"সকলো পঢ়া হৈছে"},markAll:{en:"Mark all read",as:"সকলো পঢ়া বুলি চিহ্নিত কৰক"},foot:{en:"Tap a notification to open it",as:"খুলিবলৈ এটা জাননীত টিপক"},pushEnable:{en:"Turn on notifications",as:"জাননী চালু কৰক"},pushOn:{en:"Notifications are on",as:"জাননী চালু আছে"},pushDenied:{en:"Notifications are blocked in your browser settings",as:"আপোনাৰ ব্ৰাউজাৰ ছেটিঙত জাননী অৱৰোধ কৰা আছে"},pushBusy:{en:"Please wait…",as:"অনুগ্ৰহ কৰি অপেক্ষা কৰক…"},iosTitle:{en:"Get alerts on iPhone",as:"iPhone-ত জাননী পাওক"},iosBody:{en:"Tap Share, then Add to Home Screen. Open axomexam from that icon to turn on notifications.",as:"Share টিপক, তাৰ পিছত Add to Home Screen। সেই আইকনৰ পৰা axomexam খুলি জাননী চালু কৰক।"}},Li="/data/notifications.json",js="axomexam-notif-read";let Ge=null;function ia(e){return e&&(e.id||e.href)||""}function ra(e,t){const a=ia(e);return!!a&&(t.has(a)||!!e.href&&t.has(e.href))}function _e(){if(Ge)return Ge;try{const e=JSON.parse(localStorage.getItem(js)||"[]");Ge=new Set(Array.isArray(e)?e:[])}catch{Ge=new Set}return Ge}function Bs(){try{localStorage.setItem(js,JSON.stringify([..._e()]))}catch{}}function zs(){const e=_e();return la().filter(t=>!ra(t,e)).length}function Ii(e){const t=_e();return!e||t.has(e)?!1:(t.add(e),Bs(),le(),!0)}function Ri(){const e=_e();let t=!1;la().forEach(a=>{const s=ia(a);s&&!ra(a,e)&&(e.add(s),t=!0)}),t&&(Bs(),le())}function se(e){const t=u.uiLang||"en",a=Ti[e];if(!a)return"";const s=a[t]||a.en;return typeof s=="function"?s(zs()):s}let Et=null;function la(){return Et&&Et.length?Et:Pi}function Di(e){if(!e||!e.url)return null;const t=e.title&&typeof e.title=="object"?e.title:{en:e.title,as:e.title},a=e.body||e.desc||{};return{id:e.id||e.url,href:e.url,title:{en:t.en||t.as||"",as:t.as||t.en||""},desc:{en:a.en||(typeof a=="string"?a:"")||"",as:a.as||a.en||(typeof a=="string"?a:"")||""}}}async function Hi(){try{const e=await fetch(Li,{cache:"no-store"});if(!e.ok)return;const t=await e.json(),s=(Array.isArray(t)?t:t&&t.items||[]).map(Di).filter(Boolean);if(!s.length)return;Et=s,le()}catch{}}function Fs(e){const t=u.uiLang||"en";return e&&(e[t]||e.en)||""}function le(){const e=document.getElementById("notif-list");if(!e)return;const t=se("label"),a=document.getElementById("notif-toggle");a&&(a.setAttribute("aria-label",t),a.setAttribute("title",t));const s=_e(),n=zs(),o=document.getElementById("notif-badge");o&&(o.textContent=String(n),o.hidden=n===0);const i=document.getElementById("notif-count");i&&(i.textContent=se(n?"count":"allRead"));const l=document.getElementById("notif-mark-all");l&&(l.textContent=se("markAll"),l.hidden=n===0);const r=document.getElementById("notif-head-title");r&&(r.textContent=t);const p=document.getElementById("notif-foot");p&&(p.textContent=se("foot"));const h=document.getElementById("notif-push"),m=document.getElementById("notif-push-btn"),f=document.getElementById("notif-push-note");if(h&&m&&f){const g=window.PUSH&&window.PUSH.state?window.PUSH.state():"unsupported";g==="unsupported"?h.hidden=!0:g==="default"?(h.hidden=!1,m.hidden=!1,m.disabled=!1,m.textContent=se("pushEnable"),f.hidden=!0):(h.hidden=!1,m.hidden=!0,f.hidden=!1,f.textContent=se(g==="denied"?"pushDenied":"pushOn"))}const v=document.getElementById("notif-ios");if(v){const g=!!(window.PUSH&&window.PUSH.needsInstall&&window.PUSH.needsInstall());if(v.hidden=!g,g){const y=document.getElementById("notif-ios-title"),w=document.getElementById("notif-ios-body");y&&(y.textContent=se("iosTitle")),w&&(w.textContent=se("iosBody"))}}e.innerHTML=la().map((g,y)=>{const w=ia(g);return`
      <a class="notif-item${ra(g,s)?" is-read":""}" href="${c(E(g.href))}" data-key="${c(w)}">
        <span class="notif-num">${y+1}</span>
        <span class="notif-body"><b>${c(Fs(g.title))}</b><span>${c(Fs(g.desc))}</span></span>
      </a>`}).join("")}function ji(){const e=document.querySelector(".header-center .theme-toggle");if(!e||document.getElementById("notif-wrap"))return;const t=document.createElement("div");t.className="notif-wrap",t.id="notif-wrap",t.innerHTML=`
      <button class="notif-toggle" id="notif-toggle" type="button" aria-expanded="false" aria-controls="notif-panel" aria-haspopup="true">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>
        <span class="notif-badge" id="notif-badge"></span>
      </button>
      <div class="notif-panel" id="notif-panel" hidden>
        <div class="notif-head">
          <b id="notif-head-title"></b>
          <span class="notif-head-right">
            <button class="notif-mark-all" id="notif-mark-all" type="button"></button>
            <span class="notif-count" id="notif-count"></span>
          </span>
        </div>
        <div class="notif-list" id="notif-list"></div>
        <div class="notif-ios" id="notif-ios" hidden>
          <span class="notif-ios-ico" aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 16V4"/><path d="m6 10 6-6 6 6"/><path d="M4 20h16"/></svg>
          </span>
          <span class="notif-ios-txt"><b id="notif-ios-title"></b><span id="notif-ios-body"></span></span>
        </div>
        <div class="notif-push" id="notif-push" hidden>
          <button class="notif-push-btn" id="notif-push-btn" type="button"></button>
          <span class="notif-push-note" id="notif-push-note" hidden></span>
        </div>
        <div class="notif-foot" id="notif-foot"></div>
      </div>`,e.insertAdjacentElement("afterend",t);const a=t.querySelector("#notif-toggle"),s=t.querySelector("#notif-panel"),n=t.querySelector("#notif-list"),o=t.querySelector("#notif-mark-all");window.addEventListener("axo:push-ready",le),window.addEventListener("axo:push-state",le);const i=t.querySelector("#notif-push-btn");i&&i.addEventListener("click",async p=>{p.stopPropagation(),!(!window.PUSH||!window.PUSH.enable)&&(i.disabled=!0,i.textContent=se("pushBusy"),await window.PUSH.enable(),le())});const l=()=>{s.hidden=!0,a.setAttribute("aria-expanded","false")},r=()=>{s.hidden=!1,a.setAttribute("aria-expanded","true"),le()};a.addEventListener("click",p=>{p.stopPropagation(),s.hidden?r():l()}),n.addEventListener("click",p=>{const h=p.target.closest(".notif-item");h&&(h.dataset.key&&Ii(h.dataset.key),l())}),o.addEventListener("click",p=>{p.stopPropagation(),Ri()}),document.addEventListener("click",p=>{s.hidden||t.contains(p.target)||l()}),document.addEventListener("keydown",p=>{p.key==="Escape"&&!s.hidden&&l()}),window.addEventListener("popstate",l),le(),Hi()}function Bi(){const e=document.documentElement;let t="light";try{t=localStorage.getItem("axomexam-theme")||"light"}catch{}t==="dark"?e.setAttribute("data-theme","dark"):e.removeAttribute("data-theme"),Hs(t);const a=s=>{s==="dark"?e.setAttribute("data-theme","dark"):e.removeAttribute("data-theme");try{localStorage.setItem("axomexam-theme",s)}catch{}Hs(s)};M(".theme-toggle").forEach(s=>{s.dataset.themeBound||(s.dataset.themeBound="1",s.addEventListener("click",()=>{const n=e.getAttribute("data-theme")==="dark";a(n?"light":"dark")}))})}document.addEventListener("DOMContentLoaded",()=>{Ei(),qi(),Bi(),Si(),Ci()})})();
