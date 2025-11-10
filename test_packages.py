# test_packages.py
print("Testing installed packages...")

try:
    import pandas as pd
    print('✓ pandas')
except ImportError as e:
    print('✗ pandas -', e)

try:
    import matplotlib
    print('✓ matplotlib') 
except ImportError as e:
    print('✗ matplotlib -', e)

try:
    import seaborn
    print('✓ seaborn')
except ImportError as e:
    print('✗ seaborn -', e)

try:
    from wordcloud import WordCloud
    print('✓ wordcloud')
except ImportError as e:
    print('✗ wordcloud -', e)

print('\nPackage test complete!')