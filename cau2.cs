using System;

class Program
{
    const ulong MOD = 1000000007;

    static ulong ModPow(ulong baseValue, ulong exponent, ulong mod)
    {
        ulong result = 1;
        baseValue %= mod;

        while (exponent > 0)
        {
            if ((exponent & 1) == 1)
                result = (result * baseValue) % mod;

            baseValue = (baseValue * baseValue) % mod;
            exponent >>= 1;
        }

        return result;
    }

    static ulong CountValidPasswords(ulong length)
    {
        ulong oddCount = (length + 1) / 2; // số vị trí lẻ
        ulong evenCount = length / 2;      // số vị trí chẵn

        ulong waysOdd = ModPow(5, oddCount, MOD);
        ulong waysEven = ModPow(4, evenCount, MOD);

        return (waysOdd * waysEven) % MOD;
    }

    static void Main(string[] args)
    {
        Console.Write("Nhập N – độ dài mật khẩu: ");
        ulong n = ulong.Parse(Console.ReadLine());

        ulong result = CountValidPasswords(n);

        Console.WriteLine("Kết quả (số mật khẩu hợp lệ modulo 1e9+7) là: " + result);
    }
}
