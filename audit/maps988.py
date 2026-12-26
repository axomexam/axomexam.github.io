"""Article choices for the rows of batch 988 whose answer is a phrase or a local fact."""

OVERRIDES = {
    1: 'Tertiary sector of the economy', 7: 'NITI Aayog', 15: 'Yellow Revolution',
    16: 'Reserve Bank of India', 22: 'Inflation', 25: 'Goods and Services Tax (India)',
    28: 'Goods and Services Tax (India)', 46: 'Minimum support price (India)',
    47: 'Commission for Agricultural Costs and Prices', 52: 'Make in India',
    55: '2016 Indian banknote demonetisation', 61: 'Balance of payments',
    84: 'Dipterocarpus macrocarpus', 100: 'Lokpriya Gopinath Bordoloi International Airport',
    105: 'Economy of Assam', 110: 'Sustainable Development Goal 8', 112: 'Government revenue',
    113: 'Economic development', 118: 'Economy of Assam', 120: 'Reserve Bank of India',
    127: 'Gross domestic product', 132: 'Tourism in Assam', 135: 'Atmanirbhar Bharat',
    136: 'Economy of Assam', 145: 'Skill India', 146: 'Per capita income', 149: 'Brahmaputra River',
    151: 'Economy of Assam', 154: 'Goods and Services Tax (India)', 156: 'Money creation',
    159: 'Guwahati Tea Auction Centre', 161: 'Tourism in Assam', 162: 'Economy of Assam',
    163: 'Infrastructure',
}

CLAIMS = {}

CLAIMS.update({
    15: ('Yellow Revolution', ['oilseed', 'mustard', 'edible']),
    46: ('Minimum support price (India)', ['minimum support price']),
    47: ('Commission for Agricultural Costs and Prices', ['recommend', 'price']),
    84: ('Dipterocarpus macrocarpus', ['Assam', 'state tree']),
    100: ('Lokpriya Gopinath Bordoloi International Airport', ['Guwahati']),
    105: ('Economy of Assam', ['service', 'tourism']),
    110: ('Sustainable Development Goal 8', ['growth', 'work']),
    112: ('Government revenue', ['non-tax', 'fees', 'dividend']),
    118: ('Economy of Assam', ['flood']),
    132: ('Tourism in Assam', ['tea']),
    135: ('Atmanirbhar Bharat', ['self-reliant', 'local', 'manufactur']),
    136: ('Economy of Assam', ['terrain', 'connectivity']),
    145: ('Skill India', ['skill', 'employ']),
    149: ('Brahmaputra River', ['transport', 'waterway', 'navigation']),
    151: ('Economy of Assam', ['agricultur', 'employ']),
    159: ('Guwahati Tea Auction Centre', ['auction', 'price']),
    161: ('Tourism in Assam', ['hotel', 'guide']),
    162: ('Economy of Assam', ['disparit', 'flood']),
})
