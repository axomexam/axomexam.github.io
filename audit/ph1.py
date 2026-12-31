"""Rows 0-59 of the physics bank: one written explanation per row."""

R = {
0: ("The SI unit of force is the newton, the force that gives a mass of one kilogram an acceleration of one metre per "
    "second squared. The joule measures energy, the watt power and the pascal pressure, so none of them is the unit "
    "in which force itself is quoted. Check: 'Force is measured in newtons.'",
    "বলৰ এছআই একক নিউটন, সেই বল যি এক কিলোগ্ৰাম ভৰক প্ৰতি ছেকেণ্ডত এক মিটাৰ প্ৰতি ছেকেণ্ডৰ ত্বৰণ দিয়ে। জুলে শক্তি, "
    "ৱাটে ক্ষমতা আৰু পাস্কেলে চাপ জোখে, গতিকে বলৰ একক এইবোৰৰ কোনো নহয়।"),
1: ("The SI unit of mass is the kilogram, the base unit kept as a platinum-iridium standard and now defined through "
    "the Planck constant. The gram is a thousandth of it, the pound belongs to the British system and the newton is "
    "a unit of force, not of mass. Check: 'Mass is measured in kilograms.'",
    "ভৰৰ এছআই একক কিলোগ্ৰাম, মূল একক যি প্লেটিনাম-ইৰিডিয়াম মান হিচাপে ৰখা হৈছিল আৰু এতিয়া প্লাংক ধ্ৰুৱকেদি "
    "নিৰ্ধাৰিত। গ্ৰাম ইয়াৰ এহাজাৰ ভাগ, পাউণ্ড ব্ৰিটিছ ব্যৱস্থাৰ আৰু নিউটন বলৰ একক, ভৰৰ নহয়।"),
2: ("The SI unit of thermodynamic temperature is the kelvin, the scale that begins at absolute zero and takes the "
    "triple point of water as 273.16 K. Celsius and Fahrenheit are everyday scales, and the joule is a unit of "
    "energy, so none of them is the SI base unit of temperature. "
    "Check: 'Temperature is measured in kelvin.'",
    "তাপগতীয় উষ্ণতাৰ এছআই একক কেলভিন, সেই মাপ যি পৰম শূন্যৰ পৰা আৰম্ভ হয় আৰু পানীৰ ত্ৰৈধ বিন্দুক 273.16 কেলভিন "
    "লয়। ছেলছিয়াছ আৰু ফাৰেনহাইট দৈনন্দিন মাপ আৰু জুল শক্তিৰ একক।"),
3: ("The SI system has seven base units, the metre, kilogram, second, ampere, kelvin, mole and candela, from which "
    "every other unit is derived. Five, six and nine do not match that count, and the derived units such as the "
    "newton and the joule are built from these seven. Check: 'SI has seven base units.'",
    "এছআই ব্যৱস্থাত সাতটা মূল একক আছে — মিটাৰ, কিলোগ্ৰাম, ছেকেণ্ড, এম্পিয়াৰ, কেলভিন, ম\'ল আৰু কেন্ডেলা — যাৰ পৰা "
    "আন সকলো একক উৎপন্ন হয়। পাঁচ, ছয় আৰু ন সংখ্যা এই হিচাপৰ সৈতে নিমিলে।"),
4: ("Electric current in the SI system is measured in the ampere, the base unit defined by the force between two "
    "parallel wires carrying a current. The volt measures potential difference, the ohm resistance and the coulomb "
    "charge, so none of them is the unit of current itself. "
    "Check: 'Current is measured in amperes.'",
    "এছআই ব্যৱস্থাত বৈদ্যুতিক প্ৰবাহ এম্পিয়াৰত জোখা হয়, সেই মূল একক যি দুডাল সমান্তৰাল তাৰৰ মাজৰ বলৰ দ্বাৰা "
    "নিৰ্ধাৰিত। ভল্টে বিভৱ পাৰ্থক্য, ওহমে ৰোধ আৰু কুলম্বে চাৰ্জ জোখে।"),
5: ("In terms of mass, length and time the dimensions of force are [M L T⁻²], because force is mass times "
    "acceleration and acceleration is length per time squared. The joule's dimensions are [M L² T⁻²], pressure "
    "[M L⁻¹ T⁻²] and momentum [M L T⁻¹], so none of them is the dimension of force. "
    "Check: 'Force has the dimensions [M L T⁻²].'",
    "ভৰ, দীঘ আৰু সময়ৰ হিচাপত বলৰ মাত্ৰা [M L T⁻²], কাৰণ বল = ভৰ × ত্বৰণ আৰু ত্বৰণ = দীঘ/সময়²। জুলৰ মাত্ৰা "
    "[M L² T⁻²], চাপৰ [M L⁻¹ T⁻²] আৰু ভৰবেগৰ [M L T⁻¹]।"),
6: ("The dimensional formula of work is [M L² T⁻²], because work is force times distance and force itself is "
    "[M L T⁻²], so one length is added. Force, angular momentum and momentum carry [M L T⁻²], [M L² T⁻¹] and "
    "[M L T⁻¹], so none of them is the dimension of work. "
    "Check: 'Work has the dimensions [M L² T⁻²].'",
    "কাৰ্যৰ মাত্ৰিক সূত্ৰ [M L² T⁻²], কাৰণ কাৰ্য = বল × দূৰত্ব আৰু বল [M L T⁻²], গতিকে এটা দীঘ যোগ হয়। বল, কোণীয় "
    "ভৰবেগ আৰু ভৰবেগৰ মাত্ৰা বেলেগ।"),
7: ("The dimensional formula of pressure is [M L⁻¹ T⁻²], because pressure is force divided by area and one length "
    "squared therefore moves to the denominator. Force, work and density carry [M L T⁻²], [M L² T⁻²] and [M L⁻³], so "
    "none of them is the dimension of pressure. "
    "Check: 'Pressure has the dimensions [M L⁻¹ T⁻²].'",
    "চাপৰ মাত্ৰিক সূত্ৰ [M L⁻¹ T⁻²], কাৰণ চাপ = বল ÷ কালি আৰু গতিকে এটা দীঘৰ বৰ্গ হৰত যায়। বল, কাৰ্য আৰু ঘনত্বৰ "
    "মাত্ৰা [M L T⁻²], [M L² T⁻²] আৰু [M L⁻³]।"),
8: ("Atmospheric pressure is measured with a barometer, the instrument in which a mercury column balances the weight "
    "of the air and shows about 760 millimetres at sea level. A thermometer measures temperature, a hygrometer "
    "humidity and an ammeter current, so none of them reads pressure. "
    "Check: 'A barometer measures atmospheric pressure.'",
    "বায়ুমণ্ডলীয় চাপ বেৰ\'মিটাৰেৰে জোখা হয়, সেই যন্ত্ৰ য\'ত পাৰাৰ স্তম্ভই বতাহৰ ওজনৰ সৈতে সমতা ৰাখি সাগৰ পৃষ্ঠত "
    "প্ৰায় 760 মিলিমিটাৰ দেখুৱায়। থাৰ্ম\'মিটাৰে উষ্ণতা, হাইগ্ৰ\'মিটাৰে আৰ্দ্ৰতা আৰু এমিটাৰে প্ৰবাহ জোখে।"),
9: ("The number of vibrations per second is measured in hertz, one hertz being one cycle every second. The second "
    "measures time, the metre length and the decibel the loudness of sound, so none of them is the unit of "
    "frequency. Check: 'Frequency is measured in hertz.'",
    "প্ৰতি ছেকেণ্ডৰ কম্পনৰ সংখ্যা হাৰ্টজত জোখা হয়, এক হাৰ্টজ মানে প্ৰতি ছেকেণ্ডত এটা চক্ৰ। ছেকেণ্ডে সময়, মিটাৰে "
    "দীঘ আৰু ডেচিবেলে শব্দৰ প্ৰাবল্য জোখে।"),
10: ("The rate of change of displacement of a body is called its velocity, the displacement divided by the time "
    "taken and carrying the direction of motion. Speed ignores direction, acceleration is the rate of change of "
    "velocity and momentum is mass times velocity. "
    "Check: 'Velocity is displacement per unit time.'",
    "বস্তুৰ সৰণৰ পৰিৱৰ্তনৰ হাৰক বেগ বোলে, সৰণক সময়েৰে হৰণ কৰি পোৱা আৰু গতিৰ দিশ ধৰি ৰখা। দ্ৰুতিে দিশ নধৰে, "
    "ত্বৰণ বেগৰ পৰিৱৰ্তনৰ হাৰ আৰু ভৰবেগ ভৰ × বেগ।"),
11: ("The rate of change of velocity of a body is called its acceleration, the change in velocity divided by the time "
    "taken, measured in metres per second squared. Speed is distance per time, momentum mass times velocity and "
    "displacement the change of position. Check: 'Acceleration is velocity per unit time.'",
    "বস্তুৰ বেগৰ পৰিৱৰ্তনৰ হাৰক ত্বৰণ বোলে, বেগৰ পৰিৱৰ্তনক সময়েৰে হৰণ কৰি পোৱা, মিটাৰ প্ৰতি ছেকেণ্ডৰ বৰ্গত "
    "জোখা। দ্ৰুতি দূৰত্ব ÷ সময়, ভৰবেগ ভৰ × বেগ আৰু সৰণ অৱস্থানৰ পৰিৱৰ্তন।"),
12: ("The gradient of a velocity-time graph represents acceleration, because the slope is the change in velocity "
    "divided by the change in time. Displacement is the area under the same graph, distance is its total without "
    "sign and speed is the size of velocity. "
    "Check: 'The slope of a v-t graph is acceleration.'",
    "বেগ-সময় লেখৰ ঢালে ত্বৰণ বুজায়, কাৰণ ঢাল = বেগৰ পৰিৱৰ্তন ÷ সময়ৰ পৰিৱৰ্তন। একেই লেখৰ তলৰ কালিয়ে সৰণ, "
    "চিহ্ন নোহোৱা মুঠেই দূৰত্ব আৰু বেগৰ মানেই দ্ৰুতি।"),
13: ("By calculating the area under a velocity-time graph we find the displacement, because velocity multiplied by "
    "time gives the distance moved and the area is exactly that product. Acceleration is the slope, force needs mass "
    "as well and momentum needs mass too. "
    "Check: 'The area under a v-t graph is displacement.'",
    "বেগ-সময় লেখৰ তলৰ কালি গণনা কৰিলে সৰণ পোৱা যায়, কাৰণ বেগ × সময় = যোৱা দূৰত্ব আৰু কালিয়ে ঠিক সেই গুণফল। "
    "ত্বৰণ ঢাল, বলৰ বাবে ভৰো লাগে আৰু ভৰবেগৰ বাবেও ভৰ লাগে।"),
14: ("If a body moves with constant velocity, its acceleration is zero, because acceleration is the rate of change of "
    "velocity and a constant velocity does not change. A constant but non-zero value, an increasing value or a "
    "decreasing value would all mean the speed or direction is altering. "
    "Check: 'Constant velocity means zero acceleration.'",
    "বস্তুৱে একে বেগেৰে গতি কৰিলে ত্বৰণ শূন্য, কাৰণ ত্বৰণ বেগৰ পৰিৱৰ্তনৰ হাৰ আৰু একে বেগৰ পৰিৱৰ্তন নহয়। অশূন্য "
    "ধ্ৰুৱক, বঢ়া বা কমা মানৰ অৰ্থ হ\'ব দ্ৰুতি বা দিশ সলনি হৈছে।"),
15: ("The acceleration due to gravity near the earth's surface is about 9.8 metres per second squared, the value that "
    "makes a falling body gain 9.8 metres per second of speed every second. 6.7 belongs to the moon's pull, 3.8 to "
    "Mars and 1.6 to the moon's surface. Check: 'g is about 9.8 m/s².'",
    "পৃথিৱীৰ পৃষ্ঠৰ ওচৰত মাধ্যাকৰ্ষণৰ ত্বৰণ প্ৰায় 9.8 মিটাৰ প্ৰতি ছেকেণ্ডৰ বৰ্গ, সেই মান যাৰ বাবে পৰি থকা বস্তুৱে "
    "প্ৰতি ছেকেণ্ডত 9.8 মিটাৰ প্ৰতি ছেকেণ্ড বেগ বঢ়ায়। 6.7 চন্দ্ৰৰ আৰু 1.6 চন্দ্ৰপৃষ্ঠৰ।"),
16: ("When a ball is thrown vertically upward, its velocity at the highest point is zero, because gravity has "
    "removed all the upward speed and the ball turns back from there. Maximum, equal to the initial value or "
    "infinite are impossible at that point, since the ball would otherwise keep rising. "
    "Check: 'Velocity is zero at the highest point.'",
    "বস্তু থিয়কৈ ওপৰলৈ দলিয়ালে আটাইতকৈ ওখ বিন্দুত বেগ শূন্য, কাৰণ মাধ্যাকৰ্ষণে ওপৰলৈ যোৱা গোটেই বেগ কাঢ়ি লৈছে "
    "আৰু তাতেই বস্তুটো ঘূৰি আহে। সৰ্বোচ্চ, প্ৰাৰম্ভিক বেগৰ সমান বা অসীম তাত অসম্ভৱ।"),
17: ("A quantity that has only magnitude and no direction is a speed, the scalar that tells how fast a body moves "
    "without saying where. Velocity, force and acceleration are vectors, each with a direction attached, so none of "
    "them is magnitude alone. Check: 'Speed is a scalar quantity.'",
    "কেৱল মান আছে কিন্তু দিশ নাই তেনে ৰাশি দ্ৰুতি, সেই স্কেলাৰ যি বস্তু কিমান দ্ৰুত গৈ আছে কোৱে কিন্তু ক\'লৈ নকয়। "
    "বেগ, বল আৰু ত্বৰণ ভেক্টৰ, প্ৰতিটোৰ লগত দিশ জড়িত।"),
18: ("A quantity that requires both magnitude and direction is displacement, the straight line from the starting "
    "point to the finishing point with its direction. Distance, mass and time are scalars that need no direction, so "
    "none of them is a vector. Check: 'Displacement has magnitude and direction.'",
    "মান আৰু দিশ দুয়ো লাগে তেনে ৰাশি সৰণ, আৰম্ভণিৰ পৰা শেষ বিন্দুলৈ টনা পোন ৰেখা আৰু তাৰ দিশ। দূৰত্ব, ভৰ আৰু "
    "সময় স্কেলাৰ যিবোৰলৈ দিশৰ প্ৰয়োজন নাই।"),
19: ("A body that travels 100 m in 20 s has an average speed of 5 m/s, because average speed is total distance "
    "divided by total time, 100 divided by 20. The values 20, 2 and 10 come from dividing the wrong numbers, so none "
    "of them is the average. Check: '100 m in 20 s is 5 m/s.'",
    "20 ছেকেণ্ডত 100 মিটাৰ যোৱা বস্তুৰ গড় দ্ৰুতি 5 মিটাৰ প্ৰতি ছেকেণ্ড, কাৰণ গড় দ্ৰুতি = মুঠ দূৰত্ব ÷ মুঠ সময়, "
    "100 ÷ 20। 20, 2 আৰু 10 ভুল হৰণৰ পৰা অহা মান।"),
20: ("A car moving at 20 m/s brought to rest in 4 s has a retardation of 5 m/s², because the change of velocity is 20 "
    "m/s and the time is 4 s, so 20 divided by 4 is 5. The values 80, 4 and 0.2 come from multiplying instead of "
    "dividing. Check: 'Retardation here is 5 m/s².'",
    "20 মিটাৰ প্ৰতি ছেকেণ্ড বেগেৰে যোৱা গাড়ী 4 ছেকেণ্ডত ৰখাই দিলে মন্দন 5 মিটাৰ প্ৰতি ছেকেণ্ডৰ বৰ্গ, কাৰণ বেগৰ "
    "পৰিৱৰ্তন 20 আৰু সময় 4, গতিকে 20 ÷ 4 = 5।"),
21: ("The distance travelled by a body in a given time is shown by the area under its speed-time graph, because speed "
    "multiplied by time gives distance and the area is that product. A displacement-time graph shows position, an "
    "acceleration-time graph shows how acceleration varies and a force-time graph gives impulse. "
    "Check: 'Area under a speed-time graph is distance.'",
    "নিৰ্দিষ্ট সময়ত বস্তুৱে যোৱা দূৰত্ব তাৰ দ্ৰুতি-সময় লেখৰ তলৰ কালিয়ে দেখুৱায়, কাৰণ দ্ৰুতি × সময় = দূৰত্ব আৰু "
    "কালিয়ে সেই গুণফল। সৰণ-সময় লেখে অৱস্থান দেখুৱায়।"),
22: ("The instrument used to measure the potential difference between two points is a voltmeter, connected in "
    "parallel with the component and reading in volts. An ammeter measures current in series, a galvanometer detects "
    "small currents and a potentiometer compares potentials. "
    "Check: 'A voltmeter measures potential difference.'",
    "দুটা বিন্দুৰ মাজৰ বিভৱ পাৰ্থক্য জোখা যন্ত্ৰ ভল্টমিটাৰ, অংশটোৰ সমান্তৰালভাৱে লগাই ভল্টত পঢ়া হয়। এমিটাৰে "
    "শ্ৰেণীত প্ৰবাহ জোখে, গেলভেন\'মিটাৰে সৰু প্ৰবাহ ধৰে আৰু পটেন্শিঅ\'মিটাৰে বিভৱ তুলনা কৰে।"),
23: ("The smallest measurement that an ordinary metre scale can read is 1 mm, because the smallest division marked on "
    "the scale is one millimetre. One centimetre is ten divisions, 0.1 mm would need a vernier and one metre is the "
    "whole length of the scale. Check: 'A metre scale reads to 1 mm.'",
    "সাধাৰণ মিটাৰ স্কেলত পঢ়িব পৰা আটাইতকৈ সৰু জোখ 1 মিলিমিটাৰ, কাৰণ স্কেলত চিহ্নিত আটাইতকৈ সৰু ভাগ এটা "
    "মিলিমিটাৰ। এক চেণ্টিমিটাৰ দহ ভাগ, 0.1 মিলিমিটাৰৰ বাবে ভাৰ্নিয়াৰ লাগে আৰু এক মিটাৰ গোটেই স্কেল।"),
24: ("A physical quantity that is completely described by its magnitude alone is a scalar, such as mass, time or "
    "temperature. A vector needs direction as well, a tensor needs a more complex description and a resultant is the "
    "sum of two vectors. Check: 'A scalar needs magnitude only.'",
    "কেৱল মানেৰেই সম্পূৰ্ণ বৰ্ণনা কৰিব পৰা ৰাশি স্কেলাৰ, যেনে ভৰ, সময় বা উষ্ণতা। ভেক্টৰৰ দিশও লাগে, টেনছৰৰ "
    "আৰু জটিল বৰ্ণনা লাগে আৰু লব্ধি দুটা ভেক্টৰৰ যোগফল।"),
25: ("A body starting from rest with a uniform acceleration of 2 m/s² has a speed of 10 m/s after 5 s, because v = u "
    "+ at gives 0 + 2 times 5. The values 5, 2.5 and 7 come from dividing instead of multiplying, so none of them is "
    "the speed. Check: 'v = at gives 10 m/s.'",
    "স্থিৰ অৱস্থাৰ পৰা 2 মিটাৰ প্ৰতি ছেকেণ্ডৰ বৰ্গ ত্বৰণেৰে যোৱা বস্তুৰ 5 ছেকেণ্ডৰ পিছত বেগ 10 মিটাৰ প্ৰতি ছেকেণ্ড, "
    "কাৰণ v = u + at ৰ পৰা 0 + 2 × 5। 5, 2.5 আৰু 7 ভুল হৰণৰ পৰা অহা মান।"),
26: ("A body stays in its state of rest or uniform motion unless an external force acts on it because of inertia, "
    "the property of matter that resists any change of state. Momentum is mass times velocity, action and reaction "
    "is the third law and gravitation is the attraction between masses. "
    "Check: 'Inertia keeps a body in its state.'",
    "বাহ্যিক বলে ক্ৰিয়া নকৰালৈকে বস্তু স্থিৰ বা একে গতিত থাকে তাক ইনাৰ্শিয়া বোলে, পদাৰ্থৰ সেই ধৰ্ম যি অৱস্থাৰ "
    "পৰিৱৰ্তন বাধা দিয়ে। ভৰবেগ ভৰ × বেগ, ক্ৰিয়া-প্ৰতিক্ৰিয়া তৃতীয় সূত্ৰ আৰু মহাকৰ্ষণ ভৰৰ মাজৰ আকৰ্ষণ।"),
27: ("The statement that is Newton's third law is that every action has an equal and opposite reaction, the pair of "
    "forces acting on two different bodies. Force equals mass times acceleration is the second law, a body remains at "
    "rest is the first law and momentum conservation is a consequence. "
    "Check: 'Action and reaction are equal and opposite.'",
    "নিউটনৰ তৃতীয় সূত্ৰ হ\'ল প্ৰতিটো ক্ৰিয়াৰ সমান আৰু বিপৰীত প্ৰতিক্ৰিয়া থাকে, সেই বলযুগলে দুটা বেলেগ বস্তুত "
    "কাম কৰে। F = ma দ্বিতীয় সূত্ৰ, স্থিৰতাৰ কথা প্ৰথম সূত্ৰ আৰু ভৰবেগ সংৰক্ষণ তাৰ ফল।"),
28: ("The physical quantity that measures the inertia of a body is its mass, because the more mass a body has the "
    "more force is needed to change its state of motion. Velocity describes the motion, weight is the pull of gravity "
    "on that mass and density is mass per volume. "
    "Check: 'Mass measures inertia.'",
    "বস্তুৰ ইনাৰ্শিয়া জোখা ৰাশি তাৰ ভৰ, কাৰণ ভৰ যিমান বেছি সিমান বল লাগে গতিৰ অৱস্থা সলনি কৰিবলৈ। বেগে গতি "
    "বৰ্ণনা কৰে, ওজন সেই ভৰৰ ওপৰত মাধ্যাকৰ্ষণৰ টান আৰু ঘনত্ব প্ৰতি আয়তনৰ ভৰ।"),
29: ("The momentum of a body is the product of its mass and velocity, the quantity that measures how hard it is to "
    "stop the body. Acceleration is the rate of change of velocity, force is the cause of that change and "
    "displacement is the change of position. Check: 'Momentum is mass times velocity.'",
    "বস্তুৰ ভৰবেগ তাৰ ভৰ আৰু বেগৰ গুণফল, সেই ৰাশি যি বস্তুটো ৰখোৱা কিমান কঠিন জোখে। ত্বৰণ বেগৰ পৰিৱৰ্তনৰ হাৰ, "
    "বল সেই পৰিৱৰ্তনৰ কাৰণ আৰু সৰণ অৱস্থানৰ পৰিৱৰ্তন।"),
30: ("The SI unit of momentum is the kilogram metre per second, kg·m/s, because momentum is mass times velocity and "
    "those units multiply. kg·m/s² is the newton, N·m is the joule and kg/m³ is density, so none of them is the unit "
    "of momentum. Check: 'Momentum is measured in kg·m/s.'",
    "ভৰবেগৰ এছআই একক কিলোগ্ৰাম মিটাৰ প্ৰতি ছেকেণ্ড, kg·m/s, কাৰণ ভৰবেগ = ভৰ × বেগ আৰু সেই এককবোৰ পূৰণ হয়। "
    "kg·m/s² নিউটন, N·m জুল আৰু kg/m³ ঘনত্ব।"),
31: ("The rate of change of momentum of a body equals the applied force, the statement of Newton's second law in its "
    "general form. Work done is force times distance, power is work per time and impulse is force times the time it "
    "acts. Check: 'Force equals the rate of change of momentum.'",
    "বস্তুৰ ভৰবেগৰ পৰিৱৰ্তনৰ হাৰ প্ৰয়োগ কৰা বলৰ সমান, নিউটনৰ দ্বিতীয় সূত্ৰৰ সাধাৰণ ৰূপ। কাৰ্য = বল × দূৰত্ব, "
    "ক্ষমতা = কাৰ্য ÷ সময় আৰু ঘাত = বল × ক্ৰিয়াৰ সময়।"),
32: ("Force in the SI system is measured in the newton, the unit that combines kilogram, metre and second. The joule "
    "measures energy, the watt power and the dyne is the older centimetre-gram-second unit of force, so none of them "
    "is the SI unit. Check: 'Force is measured in newtons.'",
    "এছআই ব্যৱস্থাত বল নিউটনত জোখা হয়, সেই একক যি কিলোগ্ৰাম, মিটাৰ আৰু ছেকেণ্ড লগাই গঠিত। জুলে শক্তি, ৱাটে "
    "ক্ষমতা আৰু ডাইন বলৰ পুৰণি ছিজিএছ একক।"),
33: ("The force of friction acts opposite to the direction of motion, because it always opposes the relative sliding "
    "of two surfaces in contact. Along the direction of motion, upward or perpendicular to it are wrong, since "
    "friction would then help the motion instead of resisting it. "
    "Check: 'Friction opposes motion.'",
    "ঘৰ্ষণৰ বলে গতিৰ বিপৰীত দিশত কাম কৰে, কাৰণ ই সদায় স্পৰ্শত থকা দুখন পৃষ্ঠৰ আপেক্ষিক ঘঁহনি বাধা দিয়ে। গতিৰ "
    "দিশত, ওপৰলৈ বা লম্বভাৱে হ\'লে ঘৰ্ষণে গতিক সহায়হে কৰিলেহেঁতেন।"),
34: ("Using a lubricant helps to reduce friction between two surfaces, because the oil or grease forms a thin film "
    "that keeps the rough parts from touching. Increasing the load, making the surfaces rougher and increasing weight "
    "all raise the friction instead of lowering it. "
    "Check: 'A lubricant reduces friction.'",
    "লুব্ৰিকেণ্ট ব্যৱহাৰ কৰিলে দুখন পৃষ্ঠৰ মাজৰ ঘৰ্ষণ কমে, কাৰণ তেল বা গ্ৰীজে পাতল আৱৰণ সাজি খহটা অংশবোৰক "
    "স্পৰ্শ কৰাৰ পৰা আঁতৰাই ৰাখে। ভাৰ বঢ়োৱা, পৃষ্ঠ খহটা কৰা আৰু ওজন বঢ়োৱাই ঘৰ্ষণ বঢ়ায়।"),
35: ("The work done by a force is zero when the angle between the force and the displacement is 90 degrees, because "
    "work is F d cos θ and the cosine of 90 degrees is zero. At 0 degrees the work is maximum, at 180 degrees it is "
    "negative and at 60 degrees it is half. Check: 'Work is zero at 90 degrees.'",
    "বল আৰু সৰণৰ মাজৰ কোণ 90 ডিগ্ৰী হ\'লে কৰা কাৰ্য শূন্য, কাৰণ কাৰ্য = F d cos θ আৰু cos 90° = 0। 0 ডিগ্ৰীত কাৰ্য "
    "সৰ্বোচ্চ, 180 ডিগ্ৰীত ঋণাত্মক আৰু 60 ডিগ্ৰীত আধা।"),
36: ("Work done is negative when the angle between force and displacement is 180 degrees, because the force then "
    "directly opposes the motion and the cosine is minus one. At 0 degrees the work is positive and maximum, at 90 "
    "degrees it is zero and at 30 degrees it is positive. "
    "Check: 'Work is negative at 180 degrees.'",
    "বল আৰু সৰণৰ মাজৰ কোণ 180 ডিগ্ৰী হ\'লে কাৰ্য ঋণাত্মক, কাৰণ তেতিয়া বলে গতিক পোনপটীয়াকৈ বাধা দিয়ে আৰু cos 180° "
    "= −1। 0 ডিগ্ৰীত কাৰ্য ধনাত্মক আৰু সৰ্বোচ্চ, 90 ডিগ্ৰীত শূন্য।"),
37: ("Work and energy are both measured in the joule, the SI unit that equals one newton metre. The newton measures "
    "force, the watt power and the pascal pressure, so none of them is the unit in which work and energy are "
    "accounted. Check: 'Work and energy are measured in joules.'",
    "কাৰ্য আৰু শক্তি দুয়ো জুলত জোখা হয়, সেই এছআই একক যি এক নিউটন মিটাৰৰ সমান। নিউটনে বল, ৱাটে ক্ষমতা আৰু "
    "পাস্কেলে চাপ জোখে।"),
38: ("One joule of work is done when a force of one newton moves a body through one metre, because work is force "
    "times distance. One centimetre, one kilometre and one millimetre would give 0.01, 1000 and 0.001 joule, so none "
    "of them matches the definition. Check: 'One joule is one newton metre.'",
    "এক নিউটন বলে বস্তুক এক মিটাৰ চলালে এক জুল কাৰ্য হয়, কাৰণ কাৰ্য = বল × দূৰত্ব। এক চেণ্টিমিটাৰ, এক কিলোমিটাৰ "
    "আৰু এক মিলিমিটাৰে ক্ৰমে 0.01, 1000 আৰু 0.001 জুল দিয়ে।"),
39: ("The energy possessed by a body by virtue of its motion is kinetic energy, the energy that grows with the square "
    "of the speed. Potential energy comes from position, heat energy from molecular motion and nuclear energy from "
    "the nucleus, so none of them is the energy of motion itself. "
    "Check: 'Kinetic energy is the energy of motion.'",
    "গতিৰ বাবে বস্তুৰ যি শক্তি থাকে সেয়া গতিশক্তি, দ্ৰুতিৰ বৰ্গৰ সৈতে যি বাঢ়ে। স্থিতিশক্তি অৱস্থানৰ পৰা, তাপশক্তি "
    "অণুৰ গতিৰ পৰা আৰু নিউক্লীয় শক্তি কেন্দ্ৰকৰ পৰা আহে।"),
40: ("The energy possessed by a body by virtue of its position or state is potential energy, such as a stone held at "
    "a height or a stretched spring. Kinetic energy comes from motion, sound energy from vibration and electrical "
    "energy from charge, so none of them is stored energy of position. "
    "Check: 'Potential energy is energy of position.'",
    "অৱস্থান বা অৱস্থাৰ বাবে বস্তুৰ যি শক্তি থাকে সেয়া স্থিতিশক্তি, যেনে ওখত ৰখা শিল বা টনা বসন্ত। গতিশক্তি গতিৰ "
    "পৰা, শব্দশক্তি কম্পনৰ পৰা আৰু বৈদ্যুতিক শক্তি চাৰ্জৰ পৰা আহে।"),
41: ("The kinetic energy of a body of mass 2 kg moving at 3 m/s is 9 J, because kinetic energy is half the mass times "
    "the square of the speed, 0.5 times 2 times 9. The values 18, 6 and 36 come from using the speed without squaring "
    "or squaring twice. Check: 'KE = ½mv² gives 9 J.'",
    "3 মিটাৰ প্ৰতি ছেকেণ্ড বেগেৰে যোৱা 2 কিলোগ্ৰাম ভৰৰ বস্তুৰ গতিশক্তি 9 জুল, কাৰণ গতিশক্তি = ½ × ভৰ × বেগ² = "
    "0.5 × 2 × 9। 18, 6 আৰু 36 বৰ্গ নকৰাকৈ বা দুবাৰ বৰ্গ কৰি পোৱা মান।"),
42: ("When the speed of a body is doubled its kinetic energy becomes four times, because kinetic energy depends on "
    "the square of the speed and two squared is four. Two times, half and eight times would come from a linear "
    "dependence or from cubing, so none of them is right. "
    "Check: 'Doubling the speed quadruples the KE.'",
    "বস্তুৰ দ্ৰুতি দুগুণ কৰিলে গতিশক্তি চাৰিগুণ হয়, কাৰণ গতিশক্তি দ্ৰুতিৰ বৰ্গৰ ওপৰত নিৰ্ভৰশীল আৰু 2² = 4। দুগুণ, "
    "আধা আৰু আঠগুণ ৰৈখিক বা ঘন সম্পৰ্কৰ পৰা অহা ভুল মান।"),
43: ("The energy stored in a stretched spring is elastic potential energy, the energy held in the deformation of an "
    "elastic body and released when it returns to shape. Kinetic energy needs motion, chemical energy sits in bonds "
    "and heat energy in temperature. Check: 'A stretched spring stores elastic energy.'",
    "টনা বসন্তত সাঁচি ৰখা শক্তি স্থিতিস্থাপক স্থিতিশক্তি, স্থিতিস্থাপক বস্তুৰ বিকৃতিত থকা শক্তি যি আকৌ আকাৰলৈ "
    "ঘূৰি আহিলে ওলাই যায়। গতিশক্তিৰ বাবে গতি লাগে, ৰাসায়নিক শক্তি বান্ধনিত থাকে।"),
44: ("The law of conservation of energy tells us that energy can change its form but can never be destroyed, so the "
    "total amount stays the same. Transformed, transferred and stored describe what does happen to energy, which is "
    "exactly why it is not lost. Check: 'Energy is never destroyed.'",
    "শক্তি সংৰক্ষণ সূত্ৰই কয় যে শক্তি ৰূপ সলাব পাৰে কিন্তু কেতিয়াও ধ্বংস নহয়, গতিকে মুঠ পৰিমাণ একেই থাকে। "
    "ৰূপান্তৰ, স্থানান্তৰ আৰু সাঁচনি — এইবোৰ শক্তিৰ লগত ঘটা কাম, সেই কাৰণেই ই লুপ্ত নহয়।"),
45: ("Power in the SI system is expressed in the watt, one watt being one joule of work done every second. The joule "
    "measures energy, the newton force and the kilowatt-hour energy sold by electricity boards, so none of them is "
    "the unit of power. Check: 'Power is measured in watts.'",
    "এছআই ব্যৱস্থাত ক্ষমতা ৱাটত প্ৰকাশ কৰা হয়, এক ৱাট মানে প্ৰতি ছেকেণ্ডত এক জুল কাৰ্য। জুলে শক্তি, নিউটনে বল "
    "আৰু কিল\'ৱাট-ঘণ্টাই বিদ্যুৎ ব\'ৰ্ডে বিক্ৰী কৰা শক্তি জোখে।"),
46: ("In terms of watts one horsepower is nearly 746 watt, the value that came from the work a strong horse could do "
    "in a second. 1000 watt is a kilowatt, 500 and 100 watt are far below the standard, so none of them is the "
    "horsepower. Check: 'One horsepower is about 746 W.'",
    "ৱাটত এক অশ্বশক্তি প্ৰায় 746 ৱাট, সেই মান যি এটা সবল ঘোঁৰাই এক ছেকেণ্ডত কৰিব পৰা কামৰ পৰা আহিছিল। 1000 ৱাট "
    "এক কিল\'ৱাট, 500 আৰু 100 ৱাট মানৰ বহু তলত।"),
47: ("A body of mass 10 kg lifted to a height of 5 m gains 500 J of potential energy, because the work done is m g h "
    "and 10 times 10 times 5 is 500 with g taken as 10. The values 50, 100 and 250 come from leaving out the mass or "
    "the height. Check: 'mgh gives 500 J.'",
    "10 কিলোগ্ৰাম ভৰৰ বস্তু 5 মিটাৰ ওখলৈ তোলাৰ পিছত 500 জুল স্থিতিশক্তি পায়, কাৰণ কাৰ্য = m g h আৰু g = 10 ধৰি "
    "10 × 10 × 5 = 500। 50, 100 আৰু 250 ভৰ বা উচ্চতা বাদ দি পোৱা মান।"),
48: ("The universal law of gravitation was given by Isaac Newton, who showed that the same force that pulls an apple "
    "down keeps the moon in orbit. Galileo studied falling bodies, Einstein revised gravity in 1915 and Kepler gave "
    "the laws of planetary orbits. Check: 'Newton gave the law of gravitation.'",
    "সৰ্বজনীন মহাকৰ্ষণ সূত্ৰ আইজাক নিউটনে দিছিল, যি দেখুৱালে যে সেউজীয়া ফল পেলোৱা বলেই চন্দ্ৰক কক্ষপথত ৰাখে। "
    "গেলিলেয়ে পৰি থকা বস্তু অধ্যয়ন কৰিছিল আৰু কেপলাৰে গ্ৰহৰ কক্ষপথৰ সূত্ৰ দিছিল।"),
49: ("The value of the universal gravitational constant G is 6.67 times ten to the power minus eleven newton metre "
    "squared per kilogram squared, the very small number that makes gravity weak between ordinary masses. 9.8 is the "
    "acceleration due to gravity, 3.14 is pi and the other option drops a metre from the unit. "
    "Check: 'G is 6.67 × 10⁻¹¹ N·m²/kg².'",
    "সৰ্বজনীন মহাকৰ্ষণ ধ্ৰুৱক G ৰ মান 6.67 × 10⁻¹¹ নিউটন মিটাৰ বৰ্গ প্ৰতি কিলোগ্ৰাম বৰ্গ, সেই অতি সৰু সংখ্যা যাৰ "
    "বাবে সাধাৰণ ভৰৰ মাজত মহাকৰ্ষণ দুৰ্বল। 9.8 মাধ্যাকৰ্ষণৰ ত্বৰণ আৰু 3.14 পাই।"),
50: ("The weight of a body of mass 10 kg on the earth's surface is 98 N, because weight is mass times the "
    "acceleration due to gravity and 10 times 9.8 is 98. The values 10, 9.8 and 1000 confuse mass with weight or use "
    "the wrong multiplier, so none of them is the weight. "
    "Check: 'W = mg gives 98 N.'",
    "10 কিলোগ্ৰাম ভৰৰ বস্তুৰ পৃথিৱী পৃষ্ঠত ওজন 98 নিউটন, কাৰণ ওজন = ভৰ × মাধ্যাকৰ্ষণৰ ত্বৰণ = 10 × 9.8 = 98। "
    "10, 9.8 আৰু 1000 য়ে ভৰ আৰু ওজন মিলাই দিয়ে বা ভুল গুণক ব্যৱহাৰ কৰে।"),
51: ("Heat energy is measured in the SI unit called the joule, because heat is a form of energy and shares its unit. "
    "The calorie is the older heat unit equal to about 4.18 joule, the kelvin measures temperature and the watt "
    "power. Check: 'Heat is measured in joules.'",
    "তাপশক্তি জুল নামৰ এছআই এককত জোখা হয়, কাৰণ তাপ শক্তিৰ এটা ৰূপ আৰু একেই একক ব্যৱহাৰ কৰে। কেলৰি তাপৰ পুৰণি "
    "একক যি প্ৰায় 4.18 জুল, কেলভিনে উষ্ণতা আৰু ৱাটে ক্ষমতা জোখে।"),
52: ("The instrument used to measure temperature is a thermometer, the device in which a liquid or a resistance "
    "changes with heat and gives a reading on a scale. A barometer measures pressure, a hygrometer humidity and a "
    "manometer the pressure of a gas. Check: 'A thermometer measures temperature.'",
    "উষ্ণতা জোখা যন্ত্ৰ থাৰ্ম\'মিটাৰ, সেই যন্ত্ৰ য\'ত তৰল বা ৰোধে তাপৰ সৈতে সলনি হৈ মাপত পঢ়া দিয়ে। বেৰ\'মিটাৰে "
    "চাপ, হাইগ্ৰ\'মিটাৰে আৰ্দ্ৰতা আৰু মেন\'মিটাৰে গেছৰ চাপ জোখে।"),
53: ("The normal temperature of the human body is about 37 degrees Celsius, which is 98.6 degrees Fahrenheit and is "
    "kept steady by the body's own regulation. 27, 47 and 32 are far from the healthy range, so none of them is the "
    "normal reading. Check: 'Body temperature is about 37 °C.'",
    "মানুহৰ শৰীৰৰ স্বাভাৱিক উষ্ণতা প্ৰায় 37 ডিগ্ৰী ছেলছিয়াছ, অৰ্থাৎ 98.6 ডিগ্ৰী ফাৰেনহাইট, যি শৰীৰৰ নিজা "
    "নিয়ন্ত্ৰণে স্থিৰ ৰাখে। 27, 47 আৰু 32 সুস্থ পৰিসৰৰ পৰা বহু দূৰ।"),
54: ("Heat transfer through a solid mainly takes place by conduction, the process in which particles pass energy to "
    "their neighbours without moving from their place. Convection needs a moving fluid, radiation needs no medium and "
    "evaporation is a change of state, not a mode of transfer inside a solid. "
    "Check: 'Solids conduct heat.'",
    "ঘন বস্তুৰ মাজেৰে তাপ স্থানান্তৰ মূলতঃ পৰিবহনৰ দ্বাৰা হয়, সেই প্ৰক্ৰিয়া য\'ত কণাবোৰে নিজৰ ঠাইৰ পৰা নলৰাকৈ "
    "ওচৰৰ কণালৈ শক্তি যোগায়। পৰিচালনৰ বাবে চলনশীল তৰল লাগে আৰু বিকিৰণলৈ মাধ্যমৰ প্ৰয়োজন নাই।"),
55: ("Heat transfer in liquids and gases mainly takes place by convection, the process in which the heated part of "
    "the fluid rises and the cooler part sinks, carrying energy with it. Conduction is the mode of solids, radiation "
    "needs no medium and induction is a magnetic effect, not a heat transfer. "
    "Check: 'Fluids carry heat by convection.'",
    "তৰল আৰু গেছত তাপ স্থানান্তৰ মূলতঃ পৰিচলনৰ দ্বাৰা হয়, সেই প্ৰক্ৰিয়া য\'ত তৰলৰ গৰম অংশ ওপৰলৈ উঠে আৰু ঠাণ্ডা "
    "অংশ তললৈ নামি শক্তি লগত লৈ যায়। পৰিবহন ঘন পদাৰ্থৰ আৰু বিকিৰণলৈ মাধ্যম নালাগে।"),
56: ("The mode of heat transfer that carries solar energy across empty space to the earth is radiation, because it "
    "needs no medium at all and travels as electromagnetic waves. Conduction needs a solid path, convection a fluid "
    "and diffusion the movement of particles in a medium. "
    "Check: 'Radiation crosses space.'",
    "শূন্য স্থানেদি সূৰ্যৰ শক্তি পৃথিৱীলৈ কঢ়িয়াই নিয়া তাপ স্থানান্তৰৰ ধৰণ বিকিৰণ, কাৰণ ইয়ালৈ কোনো মাধ্যমৰ "
    "প্ৰয়োজন নাই আৰু ই বিদ্যুৎ-চুম্বকীয় তৰংগ হিচাপে যায়।"),
57: ("A material that allows heat to pass through it easily is a conductor, such as copper or aluminium in which "
    "free electrons carry the energy quickly. An insulator blocks heat, a radiator gives it out and a reflector "
    "throws radiation back, so none of them lets heat through. "
    "Check: 'A conductor lets heat pass.'",
    "তাপ সহজে যাবলৈ দিয়া পদাৰ্থ পৰিবাহী, যেনে তাম বা এলুমিনিয়াম য\'ত মুক্ত ইলেকট্ৰনে শক্তি দ্ৰুত কঢ়িয়াই নিয়ে। "
    "অপৰিবাহীয়ে তাপ বাধা দিয়ে, ৰেডিয়েটৰে তাপ বাহিৰ দিয়ে আৰু ৰিফ্লেক্টৰে বিকিৰণ ঘূৰাই পঠিয়ায়।"),
58: ("Copper conducts heat most readily among these materials, because its free electrons carry energy quickly and "
    "it is used for cooking vessels and heat exchangers. Wood, rubber and plastic are insulators that hold heat back, "
    "so none of them conducts better. Check: 'Copper conducts heat best.'",
    "এই পদাৰ্থবোৰৰ ভিতৰত তামে তাপ আটাইতকৈ সহজে পৰিবহন কৰে, কাৰণ তাৰ মুক্ত ইলেকট্ৰনে শক্তি দ্ৰুত কঢ়িয়াই নিয়ে আৰু "
    "সেয়া ৰন্ধন পাত্ৰ আৰু তাপ বিনিময়কত ব্যৱহৃত। কাঠ, ৰবৰ আৰু প্লাষ্টিক অপৰিবাহী।"),
59: ("The temperature at which water boils at normal atmospheric pressure is 100 degrees Celsius, which is 212 degrees "
    "Fahrenheit. 0 degrees is the freezing point, 50 degrees is warm water and 212 is the same boiling point "
    "expressed on the Fahrenheit scale. Check: 'Water boils at 100 °C.'",
    "স্বাভাৱিক বায়ুমণ্ডলীয় চাপত পানী উতলাৰ উষ্ণতা 100 ডিগ্ৰী ছেলছিয়াছ, অৰ্থাৎ 212 ডিগ্ৰী ফাৰেনহাইট। 0 ডিগ্ৰী "
    "হিমাংক, 50 ডিগ্ৰী গৰম পানী আৰু 212 একেই উতলাৰ বিন্দু ফাৰেনহাইট মাপত।"),
}
