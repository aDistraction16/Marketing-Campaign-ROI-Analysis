import pandas as pd
import random
import numpy as np

# 1. Define the messy data components
date_formats = ['%m/%d/%Y', '%d-%b-%y', '%Y-%m-%d', '%B %d, %Y']
channels = {
    'Google': ['Google', 'google_ads', 'AdWords', 'GOOGLE', 'Google Ads'],
    'Social Media': ['Social Media', 'Facebook', 'FB', 'Instagram', 'social'],
    'Email': ['Email', 'email_marketing', 'Newsletter', 'email'],
    'Direct': ['Direct', 'direct', 'Website', '(not set)']
}
campaigns = {
    'Google': ['Q1_Search_Ads', 'Google_Promo', 'Winter_Google'],
    'Social Media': ['Q1_FB_Push', 'Winter_Social', 'FB_Campaign'],
    'Email': ['Newsletter_Jan', 'Newsletter_Feb', 'Email_Promo_Q1'],
    'Direct': ['(not set)', 'Organic', 'Direct_Traffic']
}

# 2. Create a date range for 100 days in 2025
dates = pd.date_range(start='2025-01-01', periods=100, freq='D')

# 3. Create the list of messy data
data = []
for date in dates:
    # Pick a clean channel name, then a messy version of it
    clean_channel = random.choice(list(channels.keys()))
    messy_channel = random.choice(channels[clean_channel])
    
    # Pick a campaign
    campaign = random.choice(campaigns[clean_channel])
    
    # Create a messy cost string
    cost = random.uniform(500, 3000)
    cost_format = random.choice([
        lambda x: f"${x:,.2f}",       # "$1,234.50"
        lambda x: f"{x:,.0f}",        # "1,234"
        lambda x: f"'{x:.2f}'",      # "'1234.50'"
        lambda x: f"$ {x:,.0f}",     # "$ 1,234"
        lambda x: f"{x:.2f} USD"      # "1234.50 USD"
    ])
    messy_cost = cost_format(cost)
    
    # Create a messy date string
    messy_date = date.strftime(random.choice(date_formats))
    
    data.append([messy_date, messy_channel, messy_cost, campaign])

# 4. Create the DataFrame
df = pd.DataFrame(data, columns=['Date', 'Channel', 'Daily_Cost', 'Campaign_Name'])

# 5. Save to an Excel file
file_name = 'campaign_costs.xlsx'
df.to_excel(file_name, index=False)

print(f"Successfully created '{file_name}' with 100 rows of messy data.")