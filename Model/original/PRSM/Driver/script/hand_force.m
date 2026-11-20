function Th = hand_force(Dk, K_h)
%HAND_FORCE Hand force T_h(t) of one scene (equation D2): T_h = T_d,ref(v, a_y target) + K_h*theta1_tgt.
%   At the target (steady, dry) T_s = T_h - K_h*theta1 equals T_d,ref, i.e. the driver asks for the force the reference map demands.
    Th = Dk.Td_ref + K_h * Dk.theta1_tgt;
end
