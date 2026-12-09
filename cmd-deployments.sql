\pset format csv

select cmdddname, cmddddateinposition, cmddddateoutposition, cmdddlatitude, cmdddlongitude from cmddeploymentdetails
			join cmdsitelocation on (cmddd_slid = cmdslid)
			join cmdfieldsite on (cmdsl_fsid = cmdfsid)
			where cmdslfacility like 'DWM%' and cmdddname like 'SAZ%'
			order by cmdddname
