Last: /Users/lifz0x00/Code/Python_Fundamentals/A-foundations/06-loops/01a_for_range.py

Contents
---
🟩 Interpretation
🟥 Variables
🟥 Constants
🟥 Input-Output
🟥 print Formatting (f-String)
🟥 Data Types (Basic)
Numeric Types 🟨
Text Type 🟨
Boolean Type 🟨
🟥 Type Casting
Implicit (default) 🟨
Explicit 🟨
🟥 Data Types (Advanced)
Sequence Types 🟨
Mapping Type 🟨
Set Types 🟨
Binary Types 🟨
None Type 🟨
🟥 Operators (Basic)
Arithmetic 🟨
Comparison 🟨
Logical 🟨
🟥 Operators (Advanced)
Assignment 🟨
Identity 🟨
Membership 🟨
Ternary 🟨
Bitwise 🟨
🟥 Conditions
🟥 Loops
---

🟩 Interpretation
---
python <main.py>

🟥 Variables
---
<name> = <x> # single assignment
<name>, <name>, <name> = <x>, <x>, <x> # multiple assignment
<name>, <name>, <name> = <x> # chained assignment
<name>: T = <x> # type hinting

🟥 Constants
---
from typing import Final

PHI: Final = 3.14
print("PHI: %f" % (PHI))

🟥 Input-Output
---
<name> = input("...") # only string
<name> = input() # only string
<name> = int(input("..."))
<name> = float(input("..."))

🟥 print Formatting (f-String)
---
print(f"{<name>}") # basic format
print(f"{<name>+x}") # arithemtic operations
print(f"{<name>:.2f}") # decimal places
print(f"{<name>:,}") # Thousands separator using comma or underscore
print(f"{<name>:.0%}") # percentage
print(f"{<name>:.<10} | {<name>:.<10}") # Text alignment (table format)

🟥 Data Types (Basic)
---
Numeric Types 🟨
total = -150       # int -> 
phi = 3.14159      # float -> 
scientific = 2.5e3 # complex -> 2500.0 

String Type 🟨
text = "Learn Python"

Boolean Type 🟨
bool_1 = True
bool_2 = False

🟥 Type Casting
---
Implicit (default) 🟨
result = 10 + 2.5 # int + float -> automatically becomes a float (12.5)

Explicit 🟨

🟥 Data Types (Advanced)
---
Sequence Types 🟨
daftar = ["apel", 10, True]     # 
koordinat = (-6.2088, 106.8456) # 
urutan = range(1, 6)            # Menghasilkan 1, 2, 3, 4, 5 # 

Mapping Type 🟨
lorem_ipsum;

Set Types 🟨
lorem_ipsum;

Binary Types 🟨
lorem_ipsum;

None Type 🟨
lorem_ipsum;

🟥 Operators (Basic)
---
Arithmetic 🟨
+  -> addition              -> 
-  -> subtraction           ->
*  -> multiplication        ->
/  -> division              ->
// -> floor division        ->
%  -> modulo                ->
** -> exponentiation        ->
@  -> matrix multiplication ->

Comparison 🟨
== -> a == b ->
!= -> a != b ->
>  -> a > b  ->
<  -> a < b  ->
>= -> a >= b -> 
<= -> b <= a ->

Logical 🟨
and ->
or  ->
not ->

🟥 Operators (Advanced)
---
Assignment 🟨
=   -> x = 5
+=  -> x += 3
-=  -> x -= 3
*=  -> x *= 3
/=  -> 
//= ->
%=  ->
**= ->
&=  ->

Identity 🟨
is     ->
is not ->

Membership 🟨
in     ->
not in ->

Ternary 🟨

Bitwise 🟨
&	Bitwise AND          ->
|	Bitwise OR           ->
^	Bitwise XOR          ->
~	Bitwise NOT          ->
<<	Zero-fill Left Shift ->
>>	Signed Right Shift   ->

🟥 Conditions
---

🟥 Loops
---