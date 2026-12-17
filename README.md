# E-commerce Conversion Funnel Analysis

**Submitted by:** Aryan Shukla (Roll No. 15)
**Tools:** Python (pandas), Tableau

## Dataset
User behaviour dataset of an online store (2,42,386 users, one row per user) taken from a public GitHub repository. It has sessions, product views, cart additions, wishlist (favourites) and purchases for every user.

## Data cleaning
Removed the index column, duplicate rows and duplicate users, and checked for missing and negative values (none were left). Product views were worked out as: total actions - carts - favourites - purchases. Users were grouped by number of sessions (1, 2, 3, 4+).

## Funnel stages
| Stage | Users | Meaning |
|---|---|---|
| 1. Visit | 2,42,386 | All users |
| 2. Product View | 2,29,493 | Viewed at least one product |
| 3. Add to Cart | 24,660 | Added at least one item to cart |
| 4. Purchase | 7,385 | Bought at least one item |

Each stage counts users who did that action. Because many users buy without using the cart, the stages are not strictly nested.

## Conversion between stages
- Visit to View: 94.7%
- View to Cart: 10.7%
- Overall (Visit to Purchase): 3.0%
- Of users who added to cart, only 2.4% also purchased (cart abandonment 97.6%)

## Bottlenecks
1. **Product View to Cart:** about 89% of viewers never add to cart.
2. **Cart to Purchase:** 97.6% of cart users do not buy.
3. 92% of buyers (6,790 of 7,385) purchase directly without the cart, so the cart is not working as the main buying path.

## Other findings
- More sessions means more conversion: 2.6% for 1 session, 5.6% for 4+ sessions.
- Cart rate also grows with sessions: 7.8% for 1 session, 23.5% for 4+.
- Wishlisted users converted less (1.8%) than others (3.1%), so wishlists are not turning into orders yet.

## Suggestions
- Add a clear "Add to cart" and "Buy now" button on product pages, with reviews and delivery information.
- Send cart reminder emails and notifications, and offer free delivery or a small discount on abandoned carts.
- Simplify checkout so the cart leads to a purchase quickly.
- Remind users about wishlisted items, especially when the price drops.
- Use retargeting for one-session visitors to bring them back, because repeat visitors buy more.

## Dashboard
The Tableau dashboard has five KPI cards and seven charts: a funnel, drop-off bars, two heatmaps, a bubble chart, a pie chart and a line chart. Clicking a row in the conversion heatmap filters the other charts.

## Files
- `Online_Store_Funnel_Analysis.twbx`: Tableau dashboard
- `UserBehaviour1.csv`: original dataset
- `cleaned_users.csv`: cleaned user-level data
- `funnel_analysis.py`: cleaning code (run it in the same folder as `UserBehaviour1.csv`)
