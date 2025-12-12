using System;

ulong Calc(ulong N, ulong MOD)
{
    ulong c_20 = N / 2;
    ulong c_5 = N & 1;
    return (c_20 > 0 ? c_20 * 20 : 1) * (c_5 == 1 ? 5u : 1u) % MOD;
}

ulong MOD = (ulong)Math.Pow(10, 9) + 7; 
ulong N = (ulong)Math.Pow(10, 18); //2

Console.WriteLine(Calc(N, MOD));
