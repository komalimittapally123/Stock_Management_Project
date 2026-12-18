# Real-Time Example (Telugu chatting style): Ramesh Kirana Shop

Ramesh gariki oka kirana shop undi. Mundu stock notebook lo rasevaru. Ippudu ee system vaadutunnaru.

1. Morning: Products add chesaru
   - P001 Rice 25kg, Rs.1200, qty 20, reorder 5
   - P002 Sugar 1kg, Rs.45, qty 100, reorder 20
   - P003 Cooking Oil 1L, Rs.130, qty 30, reorder 10
   (Opening stock ki system thane IN transaction rastundi.)

2. Validation: P001 malli add chesthe "already exists". Price -50 ante "cannot be negative".

3. Ammakalu (Remove stock): Biyyam 16 ammaru -> migilindi 4 -> LOW alert.
   Panchadara 85 -> migilindi 15 (LOW). Noone 30 anni ammaru -> 0 (OUT OF STOCK).
   Biyyam 4 unnappudu 10 teeyabothe: "Rejected: cannot remove 10; only 4 available."

4. Evening reports: Low-stock report lo Oil, Rice, Sugar kanipistayi -> repu wholesale lo konali.

5. Next day saruku vachindi (Add stock): Rice +40 (44), Sugar +100 (115), Oil +50 (50).

6. Movement history: anni IN/OUT transactions date tho untayi (T0001 to T0009).

7. Total inventory value: 44x1200 + 115x45 + 50x130 = Rs.64,475 (209 units).

8. Exit chesina data podu: products.json, transactions.json lo save avutundi.

Tip: sample_data/ folder lo ee final state unna files unnayi.
