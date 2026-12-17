import pandas as pd

# 1. Load and clean
raw = pd.read_csv('UserBehaviour1.csv')
df = raw.drop(columns=['Unnamed: 0']).drop_duplicates().dropna()
num = ['sessions', 'purchases', 'carted', 'favorited', 'total_actions']
df = df[(df[num] >= 0).all(axis=1)]
df = df.drop_duplicates(subset='user_id')
# total_actions counts views + carts + favourites + purchases, so views = the rest
df['views'] = df['total_actions'] - df['carted'] - df['favorited'] - df['purchases']
df = df[df['views'] >= 0]
df = df.rename(columns={'sessions': 'Sessions', 'total_actions': 'Actions'})
df['Session Band'] = pd.cut(df['Sessions'], [0, 1, 2, 3, 99], labels=['1 session', '2 sessions', '3 sessions', '4+ sessions']).astype(str)
df['Wishlisted'] = (df['favorited'] > 0).map({True: 'Wishlisted', False: 'Not wishlisted'})
df['Carted'] = (df['carted'] > 0).map({True: 'Yes', False: 'No'})
df['Purchased'] = (df['purchases'] > 0).map({True: 'Yes', False: 'No'})
df['Buyer Path'] = 'Non-buyer'
df.loc[(df.purchases > 0) & (df.carted > 0), 'Buyer Path'] = 'Via cart'
df.loc[(df.purchases > 0) & (df.carted == 0), 'Buyer Path'] = 'Direct (no cart)'
df[['user_id', 'Sessions', 'views', 'carted', 'favorited', 'purchases', 'Actions', 'Session Band', 'Wishlisted', 'Buyer Path']].to_csv('cleaned_users.csv', index=False)

# 2. One row per user per funnel stage reached
base = df[['user_id', 'Session Band', 'Wishlisted', 'Buyer Path', 'Actions', 'Carted', 'Purchased']]
stages = [('1. Visit', df.index == df.index, df['views'] == 0),
          ('2. Product View', df['views'] > 0, df['carted'] == 0),
          ('3. Add to Cart', df['carted'] > 0, df['purchases'] == 0),
          ('4. Purchase', df['purchases'] > 0, None)]
parts = []
for name, mask, dropped in stages:
    p = base[mask].copy(); p['Stage'] = name
    p['Dropped'] = dropped[mask].astype(int) if dropped is not None else 0
    parts.append(p)
long = pd.concat(parts)
long.to_csv('funnel_stages.csv', index=False)
n = [len(p) for p in parts]
print('raw', len(raw), 'clean', len(df), 'stages', n)
print('view', n[1]/n[0], 'cart', n[2]/n[1], 'buy', n[3]/n[0])
print('cart->buy same users', ((df.carted > 0) & (df.purchases > 0)).sum() / n[2])
print(df['Buyer Path'].value_counts().to_dict())
for g in ['Session Band', 'Wishlisted']:
    print((df.groupby(g)['purchases'].apply(lambda s: (s > 0).mean())).round(4).to_dict())
print(df.groupby('Session Band').apply(lambda x: (x.carted > 0).mean()).round(4).to_dict())
