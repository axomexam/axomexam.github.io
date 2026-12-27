"""Batch 1062: the seven rows whose Assamese explanation was shorter than the tautology floor."""
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/statement-conclusion/'
     'question-001.json')

FIX = {
    8: ('Two "all" links chain together: mangoes lie inside fruits and fruits lie inside foods, so every mango is a '
        'food and conclusion II follows. Conclusion I turns that chain upside down by saying no food is a mango, '
        'which cannot hold while mangoes are counted as foods. Check: "Only conclusion II follows."',
        '"সকলো আম ফল" আৰু "সকলো ফল খাদ্য" — দুয়োটা "সকলো" সংযোগ শৃংখললৈ যোগ হ’লে আম ফলৰ ভিতৰত আৰু ফল খাদ্যৰ '
        'ভিতৰত পৰে, সেয়ে প্ৰতিটো আম খাদ্য, অৰ্থাৎ সিদ্ধান্ত II অনুসৰণ কৰে। সিদ্ধান্ত I য়ে শৃংখলটো ওলোটাই কয় যে '
        'কোনো খাদ্য আম নহয়, যি আম খাদ্য হোৱাৰ লগত মিলে নাই। পৰীক্ষা: "কেৱল সিদ্ধান্ত II অনুসৰণ কৰে।"'),
    19: ('Birds lie inside animals and no animal is a living being, so nothing inside animals can be a living being: '
         'no bird is a living being, which is conclusion II. Conclusion I says some birds are living beings, and '
         'that contradicts the second statement instead of following from it. Check: "Only conclusion II follows."',
         'চৰাইবোৰ জন্তুৰ ভিতৰত পৰে আৰু কোনো জন্তু জীৱ নহয়, সেয়ে জন্তুৰ ভিতৰৰ কোনো বস্তুৱেই জীৱ হ’ব নোৱাৰে — '
         'কোনো চৰাই জীৱ নহয়, অৰ্থাৎ সিদ্ধান্ত II। সিদ্ধান্ত I য়ে কয় কিছু চৰাই জীৱ, যি দ্বিতীয় বিবৃতিৰ লগত '
         'বিৰোধ কৰে, তাৰ পৰা অনুসৰণ নকৰে। পৰীক্ষা: "কেৱল সিদ্ধান্ত II অনুসৰণ কৰে।"'),
    30: ('No rice plant is a cereal, and every crop is a rice plant, so a crop can never reach the cereal group: no '
         'crop is a cereal, which is conclusion II. Conclusion I claims some crops are cereals, and that would need a '
         'crop sitting outside the rice plants. Check: "Only conclusion II follows."',
         'কোনো ধানৰ গছ শস্য নহয়, আৰু প্ৰতিটো ফচল ধানৰ গছ, সেয়ে ফচলে শস্যৰ দলত প্ৰৱেশ কৰিবই নোৱাৰে — কোনো ফচল '
         'শস্য নহয়, অৰ্থাৎ সিদ্ধান্ত II। সিদ্ধান্ত I য়ে কয় কিছু ফচল শস্য, যাৰ বাবে ধানৰ গছৰ বাহিৰত থকা ফচল লাগি '
         'যায়। পৰীক্ষা: "কেৱল সিদ্ধান্ত II অনুসৰণ কৰে।"'),
    32: ('Clouds and vapours are declared disjoint, and every formation is a cloud, so a formation can never be a '
         'vapour: conclusion II holds. Conclusion I needs a formation among the vapours, which the first statement '
         'rules out. Check: "Only conclusion II follows."',
         'ডাৱৰ আৰু বাষ্প সম্পূৰ্ণ পৃথক বুলি কোৱা হৈছে, আৰু প্ৰতিটো গঠন ডাৱৰ, সেয়ে কোনো গঠনেই বাষ্প হ’ব নোৱাৰে — '
         'সিদ্ধান্ত II সত্য। সিদ্ধান্ত I ৰ বাবে বাষ্পৰ মাজত গঠন লাগে, যি প্ৰথম বিবৃতিয়েই নস্যাৎ কৰে। '
         'পৰীক্ষা: "কেৱল সিদ্ধান্ত II অনুসৰণ কৰে।"'),
    35: ('Roses and flowers are declared disjoint and every plant is a rose, so no plant can be a flower: conclusion '
         'II holds. Conclusion I would need a plant among the flowers, which the first statement forbids. '
         'Check: "Only conclusion II follows."',
         'গোলাপ আৰু ফুল সম্পূৰ্ণ পৃথক বুলি দিয়া আছে আৰু প্ৰতিটো উদ্ভিদ গোলাপ, সেয়ে কোনো উদ্ভিদেই ফুল হ’ব নোৱাৰে — '
         'সিদ্ধান্ত II সত্য। সিদ্ধান্ত I ৰ বাবে ফুলৰ মাজত উদ্ভিদ লাগে, যি প্ৰথম বিবৃতিয়ে নিষেধ কৰে। '
         'পৰীক্ষা: "কেৱল সিদ্ধান্ত II অনুসৰণ কৰে।"'),
    46: ('Only some mangoes are fruits, and every fruit is a food, so the mangoes that are fruits are foods: some '
         'mangoes are foods, which is conclusion II. Conclusion I stretches that to all mangoes, and the ones outside '
         'the fruit group are not covered. Check: "Only conclusion II follows."',
         'কেৱল কিছু আম ফল, আৰু প্ৰতিটো ফল খাদ্য, সেয়ে যিবোৰ আম ফল সেইবোৰ খাদ্য — কিছু আম খাদ্য, অৰ্থাৎ সিদ্ধান্ত '
         'II। সিদ্ধান্ত I য়ে তাক সকলো আমলৈ টানি দীঘল কৰে, কিন্তু ফলৰ দলৰ বাহিৰত থকা আমবোৰ তাত নপৰে। '
         'পৰীক্ষা: "কেৱল সিদ্ধান্ত II অনুসৰণ কৰে।"'),
    49: ('Every mango is a fruit, and some foods are mangoes, so those foods are fruits: some foods are fruits, which '
         'is conclusion I. Conclusion II stretches that to all foods, and the foods outside the mango group give no '
         'such guarantee. Check: "Only conclusion I follows."',
         'প্ৰতিটো আম ফল, আৰু কিছু খাদ্য আম, সেয়ে সেই খাদ্যবোৰ ফল — কিছু খাদ্য ফল, অৰ্থাৎ সিদ্ধান্ত I। সিদ্ধান্ত '
         'II য়ে তাক সকলো খাদ্যলৈ টানি দীঘল কৰে, কিন্তু আমৰ দলৰ বাহিৰত থকা খাদ্যবোৰে তেনে নিশ্চয়তা নিদিয়ে। '
         'পৰীক্ষা: "কেৱল সিদ্ধান্ত I অনুসৰণ কৰে।"'),
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, (en, as_) in FIX.items():
        qs[i]['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    print('fixed', len(FIX), 'rows; min AS chars', min(len(v[1]) for v in FIX.values()))


if __name__ == '__main__':
    main()
