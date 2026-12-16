# Write DIY candle recipe entry.txt
import os

output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)
file_path = os.path.sep.join([output_dir, "entry.txt"])

TEXT = '''
Dark Wood & Frost Jar Candle (Original DIY Blend Inspired by Mahogany Teakwood)

Not an official formula or brand copy. An original accord built strictly from public notes.

Supplies & Exact Weights:
- Soy Wax: 180 g
- Fragrance Load: 8% (14.4 g total)
  * Rich Mahogany FO: 5.4 g
  * Black Teakwood FO: 4.5 g
  * Dark Oak FO: 3.5 g
  * Frosted Lavender FO: 1.0 g
- Vessel: 8 oz glass jar
- Wick: Medium cotton (e.g., ECO 10)

Step-by-Step Instructions:
1. Secure the wick center-bottom inside the jar.
2. Melt the 180 g soy wax in a double boiler to 85°C.
3. Remove from heat and let wax cool down to 65°C.
4. Gently stir in the 14.4 g fragrance oil blend for two full minutes.
5. Pour the warm liquid wax slowly into the prepared jar.
6. Let it set completely at room temperature.
7. Trim the wick to 1/4 inch before burning.

Cure Time:
Cure for 5 days in a dry, cool space before first light.

Safety Note:
Never leave a burning candle unattended.
'''

with open(file_path, "w", encoding="utf-8") as f:
    f.write(TEXT.strip() + "\n")
