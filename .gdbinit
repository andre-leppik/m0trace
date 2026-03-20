set breakpoint auto-hw on
set print pretty on


define mp_setup_rtt
    set $rtt_addr = &_SEGGER_RTT
    eval "monitor rtt setup 0x%x 0x100", $rtt_addr

    tbreak SEGGER_RTT_Init
    commands
        set $ret_addr = $lr & ~1

        tbreak *$ret_addr 
        commands
            monitor rtt start
            monitor rtt server start 9090 0
            continue
        end

        continue
    end
end


define mp_teardown_rtt
    monitor rtt server stop 9090
    monitor rtt stop
end

