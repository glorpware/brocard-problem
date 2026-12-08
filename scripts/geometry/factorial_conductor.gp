checkFrey(n) = {
  my(F = n!, s = core(F+1,1), d = s[1], r = s[2], E, M, N, P);
  if (r%4 != 1, r = -r);
  E = ellinit([1, (d*r-1)/4, 0, F*d/64, 0]);
  M = ellminimalmodel(E);
  N = ellglobalred(E)[1];
  P = prod(i=1, primepi(n), prime(i));
  if (N != P*d^2 || M.disc != (F/64)^2*d^3, error("mismatch at ", n));
  if (setsearch([8,11,12,23],n), print([n,d,r,N,M.disc]));
};
iferr(for(n=8,40,checkFrey(n)), E, print(E); quit(1));
print("matched every n from 8 through 40");
quit
