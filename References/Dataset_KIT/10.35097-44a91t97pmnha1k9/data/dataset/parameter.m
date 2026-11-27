% Vehicle parameter
params.vehicle.l = 3;                                                       % Wheelbase of vehicle in m
params.vehicle.tw = 1.65;                                                   % Track width in m
params.vehicle.m = 2254;                                                    % Mass in kg   
params.vehicle.I = 2193;                                                    % Mass moment of inertia about z-axis in kgm^2
params.vehicle.l_f = 1.563;                                                 % distance from CoG to front axis in m
params.vehicle.l_r = 1.437;                                                 %distance from CoG to rear axis in m
params.vehicle.h = 0.4;                                                     % Height of center of gravity from ground in m

% Tire parameter
params.tire.r_dyn = 0.36;                                                   % Dynamic tire radius in m
params.tire.C_f = 234008;                                                   % Front cornering stiffness in N/rad
params.tire.C_r = 234008;                                                   % Rear cornering stiffness in N/rad

% Steering parameter
params.steering.i_Ftr_to_Mw = 0.175;                                        % Transmission ratio from tie-rod force to wheel torque

% Reference systems are ISO8855 (x-forward, y-left, z-up)
% Translation vectors are trvec_<base_frame>_to_<target_frame>
params.tf.trvec_cor_ra = [0.958, -0.159, 0];                                % Translation vector from correvit sensor to center of rear axle in m
params.tf.trvec_ra_cog = [1.437,      0, 0];                                % Translation vector from center of rear axle to center of gravity in m

% Road friction coefficients
params.mu.asphalt_a = 1.1;                                                  % Road friction coefficient of asphalt_a estimated with emergency brake tests
params.mu.cobblestone = 0.7;                                                % Road friction coefficient of cobblestone estimated with emergency brake tests



