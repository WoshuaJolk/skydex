# line strengths and profiles for the Keck stars at high resolution: only H, He and one element, everything else at -9
using Korg, NPZ, Printf
T0=parse(Float64,ARGS[1]); G0=parse(Float64,ARGS[2]); out=ARGS[3]; mkpath(out)
dTs=length(ARGS)>3 ? parse.(Float64,split(ARGS[4],",")) : [0.,-100.,100.]; dgs=length(ARGS)>4 ? parse.(Float64,split(ARGS[5],",")) : [0.]
ll=[l for l in Korg.get_VALD_solar_linelist() if 3800e-8<l.wl<7800e-8 && l.species!=Korg.Species("CH")]
li=[Korg.Line(Korg.air_to_vacuum(6707.764e-8),-0.002,Korg.Species("Li I"),0.0),Korg.Line(Korg.air_to_vacuum(6707.915e-8),-0.303,Korg.Species("Li I"),0.0)]
append!(ll,li); sort!(ll,by=l->l.wl)
win=Dict("Ca"=>[(3925.,3944.),(3958.,3982.),(4225.,4231.)],"Fe"=>[(3857.,3863.),(4044.,4049.),(4061.,4067.),(4070.,4075.),(4382.,4387.),(4403.,4408.)],"Mg"=>[(5165.,5189.)],"Na"=>[(5889.,5900.)],"Al"=>[(3960.,3965.)],"Si"=>[(3904.,3909.)],"Sr"=>[(4076.,4081.),(4214.,4219.)],"Li"=>[(6705.,6712.)],"O"=>[(7770.,7780.)])
J=[(dT,dg,el,x) for dT in dTs for dg in dgs for el in keys(win) for x in (el=="Li" ? (0.5:0.5:2.5) : el=="O" ? (-3.:0.5:-0.5) : (-6.5:0.5:-3.0))]
append!(J,[(dT,dg,"none",0.) for dT in dTs for dg in dgs]); println(length(J))
Threads.@threads :greedy for (dT,dg,el,x) in J
  o=@sprintf("%s/%+.0f_%+.1f_%s_%.2f.npz",out,dT,dg,el,x); isfile(o) && continue
  atm=Korg.interpolate_marcs(T0+dT,G0+dg,Korg.format_A_X(-5.,-4.6))
  d=Dict{String,Float64}(); el!="none" && (d[el]= el=="Li" ? x-Korg.grevesse_2007_solar_abundances[3] : x)
  A=Korg.format_A_X(-9.,-9.,d)
  W= el=="none" ? sort(vcat(values(win)...)) : win[el]
  L=[Korg.synthesize(atm,ll,A,(a,b,0.01),vmic=2.0;electron_number_density_warn_threshold=Inf) for (a,b) in W]
  npzwrite(o,Dict("w"=>vcat([s.wavelengths for s in L]...),"f"=>vcat([s.flux for s in L]...)./1e13,"c"=>vcat([s.cntm for s in L]...)./1e13))
end
println("done")
