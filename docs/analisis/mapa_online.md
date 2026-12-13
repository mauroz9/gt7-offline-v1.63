# GT7 1.63 (CUSA24767) – Mapa de la parte online del ejecutable

Direcciones con base 0x400000 (la misma convención que los parches de GoldHEN). 'Funciones que lo usan' = inicio de función más cercano (heurística: prólogo push rbp; mov rbp,rsp).

## Conexion/sesion

| Texto | Dirección texto | Referencias | Funciones que lo usan |
|---|---|---|---|
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_object.h` | 0x41f2fb4 | 4528 | 0xeaaba0, 0xeab1d0, 0xeab4f0, 0xeab590, 0xeabb00, 0xeabbd0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_array.h` | 0x41f321e | 1463 | 0xf5f780, 0xf71c50, 0xf721f0, 0xf7c0d0, 0xf826a0, 0xf82cc0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_module.h` | 0x41f2129 | 1027 | 0xea6e30, 0xea8150, 0xeb8230, 0xeb8550, 0xeb8700, 0xeb88b0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/menu/MScr` | 0x41f3000 | 536 | 0xf721f0, 0x1b63b70, 0x1c5ea50, 0x1c88700, 0x1c94810, 0x1cb5d50 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_map.h` | 0x41f2f6e | 341 | 0xeb6990, 0xf50780, 0xf5afb0, 0xf5bea0, 0xf73200, 0xf975e0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/menu/MWid` | 0x41ed100 | 326 | 0xfa4bf0, 0xfa5260, 0xfba270, 0x1b245a0, 0x1b3cb10, 0x1b3f6a0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_promise.h` | 0x41f31d0 | 310 | 0x2e27920, 0x2e27a10, 0x2e27b60, 0x2e28020, 0x2e282b0, 0x2e28540 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\adhoc/compiler/node.h` | 0x41d37df | 300 | 0x2dc9000, 0x2e25670, 0x2e85640, 0x2e89490, 0x2e89500, 0x2e89610 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\menu\src\MWidget.cpp` | 0x4168512 | 220 | 0xee0bc0, 0x1ac7510, 0x1ac7980, 0x1ac7d60, 0x1ac80c0, 0x1ac86c0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_class.h` | 0x41d48c5 | 191 | 0xfc17a0, 0x1aeb9b0, 0x1b00910, 0x2de25c0, 0x2de2a10, 0x2de2be0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\menu\src\MRenderContext` | 0x4165df6 | 189 | 0xeb7b30, 0xee94e0, 0x1ac7020, 0x1ac7200, 0x1ac7510, 0x1ac7980 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\race\race.cxx` | 0x418bf18 | 178 | 0x215a2d0, 0x218e900, 0x21c3b50, 0x21c3ce0, 0x21c40b0, 0x21c5910 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_stream_reader.h` | 0x41d3834 | 169 | 0x1aabc20, 0x1aabe50, 0x1aac1b0, 0x1aacc10, 0x1aacdd0, 0x1aacf90 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/menu/MMan` | 0x41f3119 | 161 | 0xfc1ac0, 0xfc6680, 0x1acb050, 0x1acbbf0, 0x1ad6270, 0x1ad6340 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/gtmenu/MS` | 0x41ef5a7 | 160 | 0xfaba20, 0xfabc00, 0xfabd00, 0xfabe80, 0xfac0e0, 0xfac250 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/menu/MRoo` | 0x41ef372 | 149 | 0x1af2540, 0x1af6870, 0x1afe840, 0x1b172d0, 0x1b1dad0, 0x1b200a0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\pdiext\stime\src\sme_impl.cxx` | 0x41dc9a0 | 141 | 0x32ae710, 0x32aec90, 0x32aedf0, 0x32af020, 0x32af300, 0x32af830 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\adhoc/st_type.h` | 0x41d4a78 | 138 | 0x2f086a0, 0x2f087d0, 0x2f08b00, 0x2f08bb0, 0x2f08e80, 0x2f08ef0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_string.h` | 0x41f2ed1 | 133 | 0xead630, 0xead770, 0x1c76250, 0x1ca1220, 0x1d28460, 0x1d28cc0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_value.h` | 0x41d3ad3 | 127 | 0xea9060, 0xeb3460, 0x1ae5c70, 0x1af6f30, 0x1b006d0, 0x1b02c70 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_builtin_method.h` | 0x41d4652 | 104 | 0xf9cd70, 0xf9cf00, 0xf9d0b0, 0xf9d240, 0xfc1380, 0xfcf570 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/menu/MNod` | 0x41f11db | 102 | 0xea9060, 0x1af0290, 0x1af36d0, 0x1afc820, 0x1afe660, 0x1afef40 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\pdiext\include\..\openapi\client\incl` | 0x41d8bf8 | 101 | 0x2fc9360, 0x2fced20, 0x2fd1d00, 0x2fe31e0, 0x2fe5a00, 0x2fe7960 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/menu/MRen` | 0x41ef2db | 99 | 0xeb7b30, 0xfc1ac0, 0xfc6680, 0x1b2a830, 0x1b2ae60, 0x1b33090 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\src\h_string.cpp` | 0x41d0261 | 89 | 0xead630, 0xead770, 0xeccf20, 0xf6b5e0, 0x1c76250, 0x1ca1220 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/menu/navi` | 0x4169961 | 88 | 0x1bc8860, 0x1bc8a20, 0x1bc8d70, 0x1bca090, 0x1bcb200, 0x1bcbad0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\race\consideration.cxx` | 0x418fe92 | 88 | 0x21c40b0, 0x21dea50, 0x21e0da0, 0x22568e0, 0x2258340, 0x2258760 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_thread.h` | 0x41d4813 | 87 | 0x1ad3b30, 0x1ad3d30, 0x1ad3d8b, 0x1b06c00, 0x1b06f20, 0x1b07230 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/gtengine/` | 0x3f4bff9 | 86 | 0xf51280, 0xf51430, 0xf51560, 0xf51740, 0xf517d0, 0xf51b50 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/pdistd/MP` | 0x4183824 | 85 | 0x1d0db70, 0x1d0e2b0, 0x1d0e880, 0x1d0ee50, 0x1d0f420, 0x1d0f9f0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\pdiext\stime\src\object_manager.cxx` | 0x41dabf8 | 85 | 0x329e7e0, 0x329ea60, 0x329ed70, 0x329eeb0, 0x329f070, 0x329f220 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\adhoc/m_code.h` | 0x41d1b88 | 84 | 0x2dc8930, 0x2dc9000, 0x2de9190, 0x2de91f0, 0x2e37310, 0x2e374f0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\adhoc/compiler/declarat` | 0x41d18ef | 81 | 0x2e22910, 0x2e22a60, 0x2e22fb0, 0x2e23050, 0x2e234e0, 0x2e24000 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\race\race_internal.cxx` | 0x418ec6f | 78 | 0x21c6150, 0x21e0da0, 0x2238a20, 0x2238c50, 0x2238cd0, 0x2238d30 … |
| `MLoginGT7` | 0x3d96e0f | 76 | 0x2f726c0, 0x2f72a80, 0x2f72c40, 0x2f72d20, 0x2f72eb0, 0x2f73040 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\menu\src\MManager.cpp` | 0x4165224 | 76 | 0x1aeb7d0, 0x1aeb9b0, 0x1aebc50, 0x1aebe20, 0x1aebff0, 0x1aec270 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/pdiext/MT` | 0x41719af | 76 | 0x1d0d7b0, 0x1d0d970, 0x1d0db70, 0x1d0e140, 0x1d0e2b0, 0x1d0e880 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\race\entry_slot.cxx` | 0x4191293 | 74 | 0x21c40b0, 0x21cb280, 0x21d0d30, 0x21d27d0, 0x21da7f0, 0x2251970 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\src\h_array.cpp` | 0x41ce26a | 74 | 0xeccdb0, 0xf5f780, 0xf7c0d0, 0xf82cc0, 0xfd5060, 0xfd5660 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_adhoc.h` | 0x41f20df | 73 | 0xea4bb0, 0xea6e30, 0xea7c20, 0xeb1240, 0xeb2960, 0xeb8080 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/menu/MIma` | 0x4170a49 | 72 | 0xfd3eb0, 0xfdc940, 0x1abf820, 0x1abf870, 0x1ac32c0, 0x1ad7d00 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\src/reflection_base.h` | 0x41d28dd | 72 | 0x2df92d0, 0x2e79550, 0x2e9f360, 0x2ea1a50, 0x2ea1d00, 0x2ea2230 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_parser.h` | 0x41d476e | 67 | 0x2dc9000, 0x2e80b50, 0x2e81410, 0x2e81730, 0x2e825c0, 0x2e82a10 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_iterator.h` | 0x41d49ab | 66 | 0xfaf3b0, 0xfb5930, 0xfcfc50, 0x1d0aa30, 0x200cd40, 0x2dae2e0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\menu\src\MActor.cpp` | 0x4163a86 | 63 | 0xee0ae0, 0x1aa5860, 0x1aa6130, 0x1aa6260, 0x1aa6820, 0x1aa7b70 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/menu/MPro` | 0x4166607 | 59 | 0x1af22e0, 0x1af23f0, 0x1af2540, 0x1af3260, 0x1af6870, 0x1af6df0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\menu\src\MListBox.cpp` | 0x416e31c | 57 | 0x1c06250, 0x1c8dcc0, 0x1c8e240, 0x1c8e4c0, 0x1c8e740, 0x1c8e9c0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/pdistd/MM` | 0x4187012 | 57 | 0xfc1950, 0xfc1ac0, 0x2011a70, 0x2011ba0, 0x2011c30, 0x2011d70 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\src\h_module.cpp` | 0x41ceed9 | 56 | 0xecc8b0, 0x1aebc50, 0x2dfcec0, 0x2e00d10, 0x2e00e70, 0x2e01410 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\pdiext\stime\src\core.cxx` | 0x41df802 | 56 | 0x32c9070, 0x32c9600, 0x32c98b0, 0x32c9c40, 0x32c9d40, 0x32c9ef0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\race\race_request.cxx` | 0x418df82 | 53 | 0x21993d0, 0x222f040, 0x222f1c0, 0x222f680, 0x2230290, 0x2230460 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\src\h_object.cpp` | 0x41cf55c | 53 | 0x2e13090, 0x2e13130, 0x2e131d0, 0x2e13270, 0x2e13310, 0x2e133b0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\pdiext\stime\src\negotiator.cxx` | 0x41de049 | 53 | 0x32b9b60, 0x32b9f00, 0x32b9f70, 0x32ba060, 0x32ba140, 0x32ba1f0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/menu/MAct` | 0x41ee1fb | 50 | 0x1aa5860, 0x1aa6130, 0x1aa6260, 0x1aa6820, 0x1aa7c20, 0x1aa8750 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\race\network\race_network_co` | 0x41956ed | 48 | 0x22d5430, 0x22d55c0, 0x22d56b0, 0x22d5a80, 0x22d5dd0, 0x22d5f40 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\pdiext\stime\src\peer_manager.cxx` | 0x41dbd81 | 48 | 0x32a79e0, 0x32a8030, 0x32a80a0, 0x32a8bb0, 0x32a8ec0, 0x32a9080 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\online\online_session.cxx` | 0x41f4b79 | 48 | 0x3ce2880, 0x3ce2a40, 0x3ce2c40, 0x3ce2f30, 0x3ce3190, 0x3ce3400 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\third_party\fmt\include\fmt/format-in` | 0x3e53774 | 47 | 0xd0bbe0, 0xd0bc50, 0xd0bd30, 0xd0be90, 0xd0c060, 0xd0d060 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/gtmenu/ML` | 0x3f4cc7f | 46 | 0xfd7f80, 0xfd8b30, 0xfd8c80, 0xfd8d10, 0xfd8da0, 0xfd9010 … |
| `session_id` | 0x3d8e094 | 45 | 0x5e78c0, 0x1352da0, 0x1f73270, 0x1f73300, 0x28e16b0, 0x2fdbb40 … |

## Autenticacion/PSN

| Texto | Dirección texto | Referencias | Funciones que lo usan |
|---|---|---|---|
| `game_ticket` | 0x41f1377 | 49 | 0x138ab40, 0x2fc57e0, 0x2fc5b70, 0x2fc6000, 0x2fc6680, 0x30bc750 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\pdiext\stime\src\token_manager.cxx` | 0x41db99b | 24 | 0x32a5350, 0x32a54e0, 0x32a55d0, 0x32a5710, 0x32a5870, 0x32a58e0 … |
| `next_token` | 0x41d8a94 | 21 | 0x13aea80, 0x3201620, 0x3201780, 0x3201940, 0x3201c00, 0x32030c0 … |
| `refresh_token_expires_in` | 0x41d66ef | 14 | 0x1363270, 0x136bab0, 0x303b980, 0x303bc30, 0x303bf50, 0x303c250 … |
| `access_token` | 0x41d66c9 | 12 | 0x1363270, 0x1f73c10, 0x2fe1d50, 0x2fe1e60, 0x2fe1f10, 0x2fe2070 … |
| `refresh_token` | 0x41d66e1 | 12 | 0x1363270, 0x2fe72d0, 0x2fe73e0, 0x2fe7490, 0x2fe75f0, 0x303ef00 … |
| `token_use` | 0x41d66b1 | 11 | 0x13764b0, 0x303dc70, 0x303df90, 0x303e260, 0x303e590, 0x30478d0 … |
| `token_type` | 0x41d6708 | 7 | 0x1363270, 0x1f73c80, 0x303ef00, 0x303f100, 0x303f320, 0x303f560 |
| `access_token_expires_in` | 0x41d6905 | 7 | 0x136bab0, 0x303b980, 0x303bc30, 0x303bf50, 0x303c250 |
| `psn_access_token_expires_in` | 0x41d694e | 7 | 0x136bab0, 0x303b980, 0x303bc30, 0x303bf50, 0x303c250 |
| `psn_refresh_token_expires_in` | 0x41d696a | 7 | 0x136bab0, 0x303b980, 0x303bc30, 0x303bf50, 0x303c250 |
| `refresh_token_id` | 0x41d66a0 | 6 | 0x13764b0, 0x303dc70, 0x303df90, 0x303e260, 0x303e590 |
| `id_token` | 0x41d5f06 | 5 | 0x2fe91a0, 0x2fe9320, 0x2fe9460, 0x2fe9610 |
| `token` | 0x41d5f17 | 5 | 0x2fe4560, 0x2fe46f0, 0x2fe4790, 0x2fe4940 |
| `totalEarnedToken_` | 0x41619aa | 4 | 0x12bd1e0, 0x1930d20, 0x1930f00 |
| `totalSpentToken_` | 0x41619bc | 4 | 0x12bd1e0, 0x1930d20, 0x1930f00 |
| `ticket_` | 0x4161eaf | 4 | 0x12d7110, 0x1939090, 0x1939540 |
| `std::array<vegas::common::TokenUse,4>` | 0x3dc0fa7 | 3 | 0x93a4f0, 0xf2d9f0, 0x1550690 |
| `std::array<vegas::common::TokenUse,4>::iterator` | 0x3df24fa | 3 | 0xb26f60, 0xf3f0a0, 0x1620fd0 |
| `vegas::common::TokenUse` | 0x3e4342f | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `myToken_` | 0x4162b23 | 3 | 0x1953890, 0x19541a0 |
| `psn:s2s openid id_token:psn.basic_claims id_token:birthdate id_token:email` | 0x41d9201 | 3 | 0x1683d00, 0x322a300, 0x322a7b0 |
| `Token ID > %d.  [your request = %d]` | 0x41db9e9 | 3 | 0x32a5350, 0x32a5710, 0x32a5870 |
| `Received invalid Token ID [%d]. MaxTokenNum = %d` | 0x41dbb85 | 3 | 0x32a58e0, 0x32a5ae0, 0x32a5cf0 |
| `Received invalid Token owner index [%d]` | 0x41dbbb6 | 3 | 0x32a58e0, 0x32a5ae0, 0x32a5cf0 |
| `Game ticket not found.` | 0x41f353e | 3 | 0x3cc1c60, 0x3cc30f0, 0x3cc46d0 |
| `Invalid game ticket.` | 0x41f3c08 | 3 | 0x3cd9a00, 0x3cdc1e0, 0x3cdd110 |
| `ticket0` | 0x58ea500 | 2 | 0x3cef870, 0x3cf0350 |
| `ticket1` | 0x58ea508 | 2 | 0x3cef870, 0x3cf0350 |
| `ticket2` | 0x58ea510 | 2 | 0x3cef870, 0x3cf0350 |
| `ticket3` | 0x58ea518 | 2 | 0x3cef870, 0x3cf0350 |
| `vegas::auth::GetTokenRequest` | 0x3d622bf | 2 | 0x431440, 0x673540 |
| `vegas::auth::SignInRequest` | 0x3d622dc | 2 | 0x431440, 0x673540 |
| `vegas::auth::SignOutRequest` | 0x3d622f7 | 2 | 0x431440, 0x680570 |
| `vegas::auth::UpdatePsnTokenRequest` | 0x3d62313 | 2 | 0x431440, 0x680570 |
| `vegas::auth::RuntimeInfo` | 0x3d6253d | 2 | 0x431440, 0xfe06f0 |
| `vegas::auth_private::RuntimeInfo` | 0x3d62556 | 2 | 0x431440, 0xfe06f0 |
| `vegas::auth::UserIdentity` | 0x3d62592 | 2 | 0x431440, 0xfe06f0 |
| `vegas::auth::AuthToken` | 0x3d625ac | 2 | 0x431440, 0xfe06f0 |
| `vegas::auth::User` | 0x3d62635 | 2 | 0x431440, 0xfe06f0 |
| `vegas::room::UpdateTicketRequest` | 0x3d633a1 | 2 | 0x431440, 0x8883d0 |
| `GTDataModelingSystem::RouletteTicket*` | 0x3db2f49 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteTicketHeader*` | 0x3db2f6f | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteTicketType*` | 0x3db2f9b | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteTicketTypeHeader*` | 0x3db2fc5 | 2 | 0x90c2b0, 0x15290f0 |
| `GTGameSystem::Vegas::common::TokenUse` | 0x3e4180e | 2 | 0xbe7d20, 0x16a15c0 |
| `TokenizeGroup` | 0x3e4e3e5 | 2 | 0xc29790, 0xc2bbb0 |
| `ComputeTokens` | 0x3e4e72d | 2 | 0xc2ff00 |
| `has_refresh_token_expires_in` | 0x3f8812a | 2 | 0x1363270, 0x136bab0 |
| `has_next_token` | 0x3f8a952 | 2 | 0x13aea80 |
| `Reqeusted token was already owned by PeerIndex %d` | 0x41dba5b | 2 | 0x32a5350, 0x32a58e0 |
| `Invalid Token ID [%d]` | 0x41dbad7 | 2 | 0x32a54e0, 0x32a55d0 |
| `Inappropriate game ticket.` | 0x41f3555 | 2 | 0x3cc1c60, 0x3cc30f0 |
| `TicketAppData` | 0x41f6014 | 2 | 0x3d43dc0, 0x3d43f20 |
| `rouletteTicketType_` | 0x3d78659 | 1 | 0x4f3340 |
| `rewardTicketDataId_` | 0x3d797e3 | 1 | 0x504d80 |
| `vegas::auth::GetTokenResponse` | 0x3d99ba0 | 1 | 0x673540 |
| `vegas::auth::GetUserInfoResponse` | 0x3d99bbe | 1 | 0x673540 |
| `vegas::auth::SignInNotices` | 0x3d99bdf | 1 | 0x673540 |
| `vegas::auth::SignInResult` | 0x3d9a1c0 | 1 | 0x680570 |

## Servidor GT7 (vegas/grim)

| Texto | Dirección texto | Referencias | Funciones que lo usan |
|---|---|---|---|
| `vegas::file::GetUploadURLRequest` | 0x3d62b15 | 4 | 0x431440, 0x73dd90, 0xfe06f0, 0x14d8770 |
| `vegas::ugc::ExposeRequest` | 0x3d6347e | 4 | 0x431440, 0x8d6dc0, 0xfe06f0, 0x14f4d20 |
| `vegas::ugc::GetListByIDsRequest` | 0x3d63498 | 4 | 0x431440, 0x8d6dc0, 0xfe06f0, 0x14f4d20 |
| `vegas::ugc::PutRequest` | 0x3d634eb | 4 | 0x431440, 0x8e3290, 0xfe06f0, 0x1503be0 |
| `vegas::ugc::GetListRequest` | 0x3d634b8 | 3 | 0x431440, 0xfe06f0, 0x14fc2b0 |
| `vegas::ugc::OpenRequest` | 0x3d634d3 | 3 | 0x431440, 0xfe06f0, 0x1503be0 |
| `vegas::common::DeviceProperties` | 0x3d9f03d | 3 | 0x6eecb0, 0xeebe40, 0x14d0440 |
| `vegas::common::ProductBuildInfo` | 0x3d9f05d | 3 | 0x6eecb0, 0xeebe40, 0x14d0440 |
| `vegas::common::UserProfiles` | 0x3d9f780 | 3 | 0x6fd5e0, 0xf25720, 0x14d8770 |
| `vegas::common::Users` | 0x3d9f79c | 3 | 0x6fd5e0, 0xf25720, 0x14d8770 |
| `vegas::core::api::ErrorCode` | 0x3d9f82a | 3 | 0x6fd5e0, 0xf25720, 0x14d8770 |
| `vegas::core::api::ApiError` | 0x3d9f846 | 3 | 0x6fd5e0, 0xf25720, 0x14d8770 |
| `vegas::common::AppDetailErrorCode` | 0x3e431a1 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::AuthDetailErrorCode` | 0x3e431c3 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::CaponeAction` | 0x3e431e6 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::ChatMessageType` | 0x3e43202 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::DeviceProperty` | 0x3e43221 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::DiscoverUgcType` | 0x3e4323f | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::DomainCode` | 0x3e4325e | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::DriverRating` | 0x3e43278 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::GroupIDCode` | 0x3e43294 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::MatchingDetailErrorCode` | 0x3e432af | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::MatchingRegionId` | 0x3e432d6 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::NpIssuerID` | 0x3e432f6 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::PortalDetailErrorCode` | 0x3e43310 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::PsnDetailErrorCode` | 0x3e43335 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::ReportWhat` | 0x3e43357 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::ResourceCode` | 0x3e43371 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::RoomDetailErrorCode` | 0x3e4338d | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::RuntimePlatformType` | 0x3e433b0 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::SelectionFilter` | 0x3e433d3 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::SportsMode` | 0x3e433f2 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::SportsmanshipRating` | 0x3e4340c | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::TokenUse` | 0x3e4342f | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::UgcScope` | 0x3e43447 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::UgcStatus` | 0x3e4345f | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::UgcType` | 0x3e43478 | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `vegas::common::UserDetailErrorCode` | 0x3e4348f | 3 | 0xbe7d20, 0xf4d5e0, 0x16a7050 |
| `/APP_DATA/grim/file/asset/scene/misc/%s` | 0x419d577 | 3 | 0x239c950, 0x249f730, 0x24a98b0 |
| `vegas::activity::CommentRequest` | 0x3d6219f | 2 | 0x431440, 0x665d70 |
| `vegas::activity::DeleteRequest` | 0x3d621bf | 2 | 0x431440, 0x665d70 |
| `vegas::activity::GetListRequest` | 0x3d621de | 2 | 0x431440, 0x665d70 |
| `vegas::activity::NewsFeedRequest` | 0x3d621fe | 2 | 0x431440, 0x665d70 |
| `vegas::analytics::RegisterClientLogRequest` | 0x3d62244 | 2 | 0x431440, 0x673540 |
| `vegas::analytics::SendActionLogRequest` | 0x3d62298 | 2 | 0x431440, 0x673540 |
| `vegas::auth::GetTokenRequest` | 0x3d622bf | 2 | 0x431440, 0x673540 |
| `vegas::auth::SignInRequest` | 0x3d622dc | 2 | 0x431440, 0x673540 |
| `vegas::auth::SignOutRequest` | 0x3d622f7 | 2 | 0x431440, 0x680570 |
| `vegas::auth::UpdatePsnTokenRequest` | 0x3d62313 | 2 | 0x431440, 0x680570 |
| `vegas::championship::EnterLeagueRequest` | 0x3d62336 | 2 | 0x431440, 0x69a8a0 |
| `vegas::championship::GetEntryStatusRequest` | 0x3d6235e | 2 | 0x431440, 0x69a8a0 |
| `vegas::championship::GetFriendRankingRequest` | 0x3d62389 | 2 | 0x431440, 0x69a8a0 |
| `vegas::championship::GetLeagueEntryRequest` | 0x3d623b6 | 2 | 0x431440, 0x69a8a0 |
| `vegas::championship::GetPrizeResultRequest` | 0x3d623e1 | 2 | 0x431440, 0x6a72e0 |
| `vegas::championship::GetRegistrationInfoRequest` | 0x3d6240c | 2 | 0x431440, 0x6c6590 |
| `vegas::championship::GetSeasonListRequest` | 0x3d6243c | 2 | 0x431440, 0x6c6590 |
| `vegas::championship::GetUserRankListRequest` | 0x3d62466 | 2 | 0x431440, 0x6d3e20 |
| `vegas::collection::GetIDListRequest` | 0x3d624b8 | 2 | 0x431440, 0x6e2370 |
| `vegas::collection::GetListRequest` | 0x3d624dc | 2 | 0x431440, 0x6e2370 |
| `vegas::auth::RuntimeInfo` | 0x3d6253d | 2 | 0x431440, 0xfe06f0 |

## Perfil/guardado

| Texto | Dirección texto | Referencias | Funciones que lo usan |
|---|---|---|---|
| `MSessionUserProfile` | 0x3f492f8 | 24 | 0xed60b0, 0xf4f0b0, 0xf4f1e0, 0xf4f460, 0xf4f6e0, 0xf4f960 … |
| `profile` | 0x41d8789 | 13 | 0x13a5b00, 0x31d70d0, 0x31d7430, 0x31d7620, 0x31d78f0, 0x31da590 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\gtengine\src\MSessionUs` | 0x3f4930c | 12 | 0xed60b0, 0xf4f1e0, 0xf4f460, 0xf4f6e0, 0xf4f960, 0xf4fcd0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/gtengine/` | 0x3f493b0 | 11 | 0xf4f1e0, 0xf4f460, 0xf4f6e0, 0xf4f960, 0xf4fcd0, 0xf4ff50 |
| `MPDINetworkUserProfile` | 0x4185e9e | 8 | 0x2058d80, 0x2058f10, 0x20590d0, 0x20591e0, 0x20593a0, 0x20594b0 … |
| `UserProfile` | 0x41d8dfa | 7 | 0x3219470, 0x321a930, 0x321d730, 0x321f5b0, 0x3220b50, 0x3221930 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\modules\include\adhoc/pdistd/MP` | 0x4185f14 | 6 | 0x2058f10, 0x20590d0, 0x20591e0, 0x20593a0, 0x20594b0 |
| `user_profiles` | 0x41d8af3 | 6 | 0x13aea80, 0x321b870, 0x321b9c0, 0x321bb50, 0x321bdf0 |
| `SportProfile` | 0x41d8d82 | 4 | 0x3211340, 0x32133a0, 0x3214ec0, 0x3224820 |
| `vegas::common::UserProfiles` | 0x3d9f780 | 3 | 0x6fd5e0, 0xf25720, 0x14d8770 |
| `std::vector<vegas::common::UserProfile>` | 0x3deb974 | 3 | 0xad42d0, 0xf3f0a0, 0x160d9b0 |
| `std::vector<vegas::common::UserProfile>::iterator` | 0x3e09749 | 3 | 0xbb8260, 0xf3f0a0, 0x1677f70 |
| `profile_` | 0x4161aa8 | 3 | 0x1932220, 0x19326c0 |
| `profileSetting_` | 0x416278b | 3 | 0x194b570, 0x194d580 |
| `/USERDATA/gt7data/camera/camera_motion.json` | 0x4176f68 | 3 | 0x1de8710, 0x1ded6b0 |
| `SaveDataGT7` | 0x464ca17 | 3 | 0x3869470, 0x3869890 |
| `vegas::user::SportProfile` | 0x3d626ea | 2 | 0x431440, 0xfe06f0 |
| `vegas::user::UserProfile` | 0x3d628f8 | 2 | 0x431440, 0xfe06f0 |
| `vegas::user::UserProfiles` | 0x3d62911 | 2 | 0x431440, 0xfe06f0 |
| `vegas::user::SearchUserProfileRequest` | 0x3d63613 | 2 | 0x431440, 0x8f0050 |
| `vegas::user::UpdateSportProfileRequest` | 0x3d63700 | 2 | 0x431440, 0x8fd350 |
| `vegas::user::UpdateUserProfileRequest` | 0x3d63727 | 2 | 0x431440, 0x8fd350 |
| `GTGame::UserData::LiveryLightCoverType` | 0x3d67a86 | 2 | 0x455770, 0x125d290 |
| `GTGame::UserData::StyleCustomType` | 0x3d67b3e | 2 | 0x455770, 0x125d290 |
| `GTGame::UserData::LiveryItemType` | 0x3d67b97 | 2 | 0x455770, 0x125d290 |
| `GTGame::UserData::LiveryItem` | 0x3d67bb8 | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::DataTemplate<1280723284, 11, GTGame::UserData::LiveryItem, fal` | 0x3d67bd5 | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::LiverySetItemType` | 0x3d67c3d | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::LiverySetItem` | 0x3d67c61 | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::DataTemplate<1212500308, 11, GTGame::UserData::LiverySetItem>:` | 0x3d67c81 | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::StyleItemType` | 0x3d67cde | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::StyleItem` | 0x3d67cfe | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::DataTemplate<1398032724, 11, GTGame::UserData::StyleItem, fals` | 0x3d67d1a | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::CarColItemData` | 0x3d67de0 | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::IndexedDataTemplate<1128483158, 2, GTGame::UserData::CarColIte` | 0x3d67e01 | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::CarDictionaryItemData` | 0x3d67e83 | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::IndexedDataTemplate<828982339, 2, GTGame::UserData::CarDiction` | 0x3d67eab | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::CustomStatusItemData` | 0x3d67f31 | 2 | 0x455770, 0x1266400 |
| `GTGame::UserData::EntitlementItemData` | 0x3d67fe6 | 2 | 0x455770, 0x126d700 |
| `GTGame::UserData::IndexedDataTemplate<1163151702, 1, GTGame::UserData::Entitleme` | 0x3d6800c | 2 | 0x455770, 0x126d700 |
| `GTGame::UserData::EventRecordItemData` | 0x3d68098 | 2 | 0x455770, 0x126d700 |
| `GTGame::UserData::IndexedDataTemplate<1163285065, 3, GTGame::UserData::EventReco` | 0x3d680be | 2 | 0x455770, 0x126d700 |
| `GTGame::UserData::BrandCentralWishListInventoryData::WishListItem` | 0x3d6915c | 2 | 0x46d3e0, 0x134a520 |
| `GTGame::UserData::LegendCarWishListInventoryData` | 0x3d6919e | 2 | 0x46d3e0, 0x134a520 |
| `GTGame::UserData::LegendCarWishListInventoryData::WishListItem` | 0x3d691cf | 2 | 0x46d3e0, 0x134a520 |
| `GTGame::UserData::UsedCarWishListInventoryData` | 0x3d6920e | 2 | 0x46d3e0, 0x134a520 |
| `GTGame::UserData::UsedCarWishListInventoryData::WishListItem` | 0x3d6923d | 2 | 0x46d3e0, 0x1352da0 |
| `GTGame::UserData::BatchAttr*` | 0x3db46fe | 2 | 0x90c2b0, 0x1539340 |
| `GTGame::UserData::BatchBuffer*` | 0x3db471b | 2 | 0x90c2b0, 0x1539340 |
| `GTGame::UserData::BatchBufferInfoInterface*` | 0x3db473a | 2 | 0x90c2b0, 0x1539340 |
| `GTGame::UserData::BatchData*` | 0x3db4766 | 2 | 0x90c2b0, 0x1539340 |
| `GTGame::UserData::StyleItemData*` | 0x3db4783 | 2 | 0x90c2b0, 0x1539340 |
| `vegas::save::SaveDataBlob*` | 0x3db4bea | 2 | 0x90c2b0, 0x1539340 |
| `vegas::save::SaveDataBlobIDMap*` | 0x3db4c05 | 2 | 0x90c2b0, 0x1539340 |
| `std::array<GTGame::UserData::EventResultType,5>` | 0x3db4d25 | 2 | 0x90c2b0, 0x1539340 |
| `std::array<GTGame::UserData::KeyAssignSuperPortListType,2>` | 0x3db4d55 | 2 | 0x90c2b0, 0x1539340 |
| `std::array<GTGame::UserData::KeyAssignType,9>` | 0x3db4d90 | 2 | 0x90c2b0, 0x1539340 |
| `std::array<GTGame::UserData::QuestProgressType,64>` | 0x3db4dbe | 2 | 0x90c2b0, 0x1539340 |
| `std::array<GTGame::UserData::StepProgressType,16>` | 0x3db4df1 | 2 | 0x90c2b0, 0x1539340 |
| `std::map<std::string,GTGameSystem::Vegas::save::SaveDataBlob>` | 0x3dc6a05 | 2 | 0x961820, 0x155f040 |

## Tienda/concesionarios

| Texto | Dirección texto | Referencias | Funciones que lo usan |
|---|---|---|---|
| `delivery_dealer` | 0x41f0df3 | 6 | 0x3871d80, 0x387ba30, 0x3958fc0 |
| `BrandCentralWishListInventoryData` | 0x416331f | 4 | 0x19e7dc0, 0x19e8210, 0x19e9330, 0x19ead10 |
| `LegendCarWishListInventoryData` | 0x4163365 | 4 | 0x19ec000, 0x19ec460, 0x19eca30, 0x19ed7d0 |
| `UsedCarWishListInventoryData` | 0x41633a5 | 4 | 0x19ee990, 0x19eedf0, 0x19ef3c0, 0x19f0160 |
| `BrandCentralMuseum` | 0x41f1548 | 4 | 0x3a9b720 |
| `MFontCatalogFace` | 0x416ce95 | 3 | 0x1c50290, 0x1c50740, 0x1c51150 |
| `Usedcar_CarDelivery_AsiaOceania` | 0x41f0e52 | 3 | 0x3967890 |
| `used_car_dealer` | 0x41f2aea | 3 | 0x39554f0, 0x3c241c0 |
| `GTCarParameter::DMS_TUNING_SHOP_LEVEL` | 0x3d63ab9 | 2 | 0x431440, 0xfe06f0 |
| `GTGame::UserData::BrandCentralWishListInventoryData::WishListItem` | 0x3d6915c | 2 | 0x46d3e0, 0x134a520 |
| `GTGame::UserData::LegendCarWishListInventoryData` | 0x3d6919e | 2 | 0x46d3e0, 0x134a520 |
| `GTGame::UserData::LegendCarWishListInventoryData::WishListItem` | 0x3d691cf | 2 | 0x46d3e0, 0x134a520 |
| `GTGame::UserData::UsedCarWishListInventoryData` | 0x3d6920e | 2 | 0x46d3e0, 0x134a520 |
| `GTGame::UserData::UsedCarWishListInventoryData::WishListItem` | 0x3d6923d | 2 | 0x46d3e0, 0x1352da0 |
| `GTDataModelingSystem::TuningShopItem*` | 0x3db3ea8 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::TuningShopItemHeader*` | 0x3db3ece | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::TuningShopLevel*` | 0x3db3efa | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::TuningShopLevelHeader*` | 0x3db3f21 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::TuningShopMessages*` | 0x3db3f4e | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::TuningShopMessagesHeader*` | 0x3db3f78 | 2 | 0x90c2b0, 0x15290f0 |
| `gtcom::brand_central::Brand*` | 0x3db4b0e | 2 | 0x90c2b0, 0x1539340 |
| `std::map<std::string,gtcom::brand_central::Brand>` | 0x3dc6b34 | 2 | 0x961820, 0x155f040 |
| `std::vector<GTGame::UserData::BrandCentralWishListInventoryData::WishListItem>` | 0x3dd4e48 | 2 | 0x9eda40, 0x15c1350 |
| `std::vector<GTGame::UserData::LegendCarWishListInventoryData::WishListItem>` | 0x3dd8121 | 2 | 0xa042b0, 0x15c8490 |
| `std::vector<GTGame::UserData::UsedCarWishListInventoryData::WishListItem>` | 0x3ddb164 | 2 | 0xa1ed10, 0x15ce600 |
| `std::map<std::string,gtcom::brand_central::Brand>::iterator` | 0x3df4dfa | 2 | 0xb3df70, 0x1627400 |
| `std::pair<std::string,gtcom::brand_central::Brand>` | 0x3df4e36 | 2 | 0xb3df70, 0x1627400 |
| `std::vector<GTGame::UserData::BrandCentralWishListInventoryData::WishListItem>::` | 0x3df9dfd | 2 | 0xb609e0, 0x1653090 |
| `std::vector<GTGame::UserData::LegendCarWishListInventoryData::WishListItem>::ite` | 0x3dfa27a | 2 | 0xb609e0, 0x1653090 |
| `std::vector<GTGame::UserData::UsedCarWishListInventoryData::WishListItem>::itera` | 0x3dfb8c0 | 2 | 0xb6b9b0, 0x1659260 |
| `GTDataModelingSystem::eTuningShopItem` | 0x3e2e0db | 2 | 0xbe0e30, 0x16a15c0 |
| `GTDataModelingSystem::eTuningShopLevel` | 0x3e2e101 | 2 | 0xbe0e30, 0x16a15c0 |
| `GTDataModelingSystem::eTuningShopMessages` | 0x3e2e128 | 2 | 0xbe0e30, 0x16a15c0 |
| `GTDataModelingSystem::eUsedCarOwnerCarDescriptionMessagesID` | 0x3e2e152 | 2 | 0xbe0e30, 0x16a15c0 |
| `InDealer_` | 0x3f67581 | 2 | 0x10ca7a0 |
| `BrandCentralWishListItemData` | 0x4163341 | 2 | 0x19e8210, 0x19ead10 |
| `LegendCarWishListItemData` | 0x4163384 | 2 | 0x19ec460, 0x19ed7d0 |
| `UsedCarWishListItemData` | 0x41633c2 | 2 | 0x19eedf0, 0x19f0160 |
| `PurchaseLegendCar` | 0x41f23d3 | 2 | 0x3b47420, 0x3bb1be0 |
| `legend_car_dealer` | 0x41f2afa | 2 | 0x39554f0, 0x3c241c0 |
| `brand_central_dealer` | 0x41f2b0c | 2 | 0x39554f0, 0x3c241c0 |
| `GTGameSystem::BrandCentral::MBrandDiscount` | 0x3d692cd | 1 | 0x46d3e0 |
| `GTGameSystem::BrandCentral::MBrandInvitation` | 0x3d69327 | 1 | 0x46d3e0 |
| `GTGameSystem::BrandCentral::MBrandSelectionBrandItemInfo` | 0x3d69394 | 1 | 0x46d3e0 |
| `GTGameSystem::BrandCentral::MBrandSelectionCountryItemInfo` | 0x3d693f4 | 1 | 0x46d3e0 |
| `GTGameSystem::BrandCentral::MBrandSelectionInfo` | 0x3d69455 | 1 | 0x46d3e0 |
| `GTGameSystem::BrandCentral::MBrandInfo` | 0x3d695bb | 1 | 0x46d3e0 |
| `GTGameSystem::BrandCentral::MCarInfo` | 0x3d69642 | 1 | 0x46d3e0 |
| `GTGameSystem::BrandCentral::MCarModelInfo` | 0x3d6967e | 1 | 0x46d3e0 |
| `GTGameSystem::BrandCentral::MBrandCentralBehavior` | 0x3d696a8 | 1 | 0x46d3e0 |
| `GTGameSystem::OnlineCarShop::Discount` | 0x3d7603b | 1 | 0x4de2f0 |
| `GTGameSystem::OnlineCarShop::SoldoutInfo` | 0x3d76072 | 1 | 0x4de2f0 |
| `GTGameSystem::OnlineCarShop::Car` | 0x3d76119 | 1 | 0x4de2f0 |
| `GTGameSystem::OnlineCarShop::WishListItem` | 0x3d7613a | 1 | 0x4de2f0 |
| `GTGameSystem::OnlineCarShop::TradeInCarProperty` | 0x3d76174 | 1 | 0x4de2f0 |
| `GTGameSystem::OnlineCarShop::TradeInCarPropertyDetail` | 0x3d761b9 | 1 | 0x4de2f0 |
| `GTGameSystem::OnlineCarShop::MSystemBehavior` | 0x3d761ef | 1 | 0x4de2f0 |
| `shop_car_acquired` | 0x3d7c7d6 | 1 | 0x540b80 |
| `shop_car_sold` | 0x3d7c80b | 1 | 0x5417d0 |
| `shop_maintenance_and_service` | 0x3d7c85b | 1 | 0x5433d0 |

## Regalos/recompensas

| Texto | Dirección texto | Referencias | Funciones que lo usan |
|---|---|---|---|
| `game_ticket` | 0x41f1377 | 49 | 0x138ab40, 0x2fc57e0, 0x2fc5b70, 0x2fc6000, 0x2fc6680, 0x30bc750 … |
| `rewards_` | 0x3d74e38 | 13 | 0x4cc7b0, 0x573890, 0x598860, 0x5f7c50, 0x3879630, 0x38798c0 … |
| `rewards` | 0x41d7ce3 | 11 | 0x13810e0, 0x139c6b0, 0x3079820, 0x3079970, 0x30799f0, 0x3079b70 … |
| `reward_` | 0x3d74de0 | 6 | 0x4cc7b0, 0x4f3340, 0x573890, 0x5f7c50, 0x38802e0, 0x3a889a0 |
| `GiftInventoryData` | 0x4161e6a | 4 | 0x199ad40, 0x199b190, 0x199c410, 0x199e350 |
| `rouletteid_` | 0x4161e89 | 4 | 0x12cf0a0, 0x19385a0, 0x1938690 |
| `ticket_` | 0x4161eaf | 4 | 0x12d7110, 0x1939090, 0x1939540 |
| `ccAcquiredRewardFlags_` | 0x4162d12 | 4 | 0x1255610, 0x19564b0, 0x1956990 |
| `rewardId_` | 0x3d794fd | 3 | 0x504d80 |
| `Reward` | 0x3daab74 | 3 | 0x3162b10, 0x3165250, 0x31685f0 |
| `raceEventRewards_` | 0x41614e7 | 3 | 0x192afe0, 0x192be20 |
| `onlineTimeTrialRewardReceivedEvents_` | 0x416150a | 3 | 0x192afe0, 0x192be20 |
| `pointRaceRewardReceivedSeasons_` | 0x416152f | 3 | 0x192afe0, 0x192be20 |
| `birthdayGift_` | 0x416164d | 3 | 0x192afe0, 0x192be20 |
| `receivedVegasRewardGetListSortKey_` | 0x4161e17 | 3 | 0x1937eb0, 0x1938020 |
| `reward_id` | 0x41f1cb3 | 3 | 0x3b0cf00, 0x3b0d980, 0x3b10340 |
| `Game ticket not found.` | 0x41f353e | 3 | 0x3cc1c60, 0x3cc30f0, 0x3cc46d0 |
| `Invalid game ticket.` | 0x41f3c08 | 3 | 0x3cd9a00, 0x3cdc1e0, 0x3cdd110 |
| `ticket0` | 0x58ea500 | 2 | 0x3cef870, 0x3cf0350 |
| `ticket1` | 0x58ea508 | 2 | 0x3cef870, 0x3cf0350 |
| `ticket2` | 0x58ea510 | 2 | 0x3cef870, 0x3cf0350 |
| `ticket3` | 0x58ea518 | 2 | 0x3cef870, 0x3cf0350 |
| `vegas::entitlement::GetRewardListRequest` | 0x3d62aa8 | 2 | 0x431440, 0x723a80 |
| `vegas::reward::GetListRequest` | 0x3d6316e | 2 | 0x431440, 0x8361c0 |
| `vegas::reward::GetRewardItemRequest` | 0x3d6318c | 2 | 0x431440, 0x843b00 |
| `vegas::room::UpdateTicketRequest` | 0x3d633a1 | 2 | 0x431440, 0x8883d0 |
| `rouletteCarIdx_` | 0x3d762a6 | 2 | 0x4de2f0, 0x4f3340 |
| `rouletteCarList_` | 0x3d762b6 | 2 | 0x4de2f0, 0x4f3340 |
| `rouletteVariationList_` | 0x3d762c7 | 2 | 0x4de2f0, 0x4f3340 |
| `cmnrewards_` | 0x3d80e0c | 2 | 0x573890, 0x598860 |
| `GTDataModelingSystem::QuestRewards*` | 0x3db2731 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::QuestRewardsHeader*` | 0x3db2755 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RaceEventRewardCarGroup*` | 0x3db29d7 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RaceEventRewardCarGroupHeader*` | 0x3db2a06 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RaceEventRewardCars*` | 0x3db2a3b | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RaceEventRewardCarsHeader*` | 0x3db2a66 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RaceEventRewards*` | 0x3db2a97 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RaceEventRewardsHeader*` | 0x3db2abf | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteItemID*` | 0x3db2e4b | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteItemIDHeader*` | 0x3db2e71 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteLineUp*` | 0x3db2e9d | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteLineUpHeader*` | 0x3db2ec3 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteRewardType*` | 0x3db2eef | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteRewardTypeHeader*` | 0x3db2f19 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteTicket*` | 0x3db2f49 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteTicketHeader*` | 0x3db2f6f | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteTicketType*` | 0x3db2f9b | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::RouletteTicketTypeHeader*` | 0x3db2fc5 | 2 | 0x90c2b0, 0x15290f0 |
| `std::vector<GTGameSystem::Vegas::reward::Reward>` | 0x3de3213 | 2 | 0xa747c0, 0x15e9820 |
| `std::vector<GTGameSystem::Vegas::entitlement::EntitlementReward>::iterator` | 0x3e00f09 | 2 | 0xb8c3a0, 0x1665600 |
| `std::vector<GTGameSystem::Vegas::reward::Reward>::iterator` | 0x3e0128f | 2 | 0xb8c3a0, 0x1665600 |
| `GTGame::UserData::GIFTITEMSTATUS` | 0x3e2e59a | 2 | 0xbe0e30, 0x16a15c0 |
| `RewardID_AllGold_` | 0x3f7179b | 2 | 0x1163a20, 0x11880a0 |
| `RewardID_AllBronze_` | 0x3f717ad | 2 | 0x1163a20, 0x11880a0 |
| `Reward_` | 0x3f75ab9 | 2 | 0x10dbed0, 0x11ce9d0 |
| `RewardCarGroup_` | 0x3f75d9d | 2 | 0x11ce9d0 |
| `GIFTIT` | 0x4161e10 | 2 | 0x1274720, 0x1999930 |
| `GIFTIV` | 0x4161e63 | 2 | 0x12d6400, 0x199a460 |
| `GiftItemData` | 0x4161e7c | 2 | 0x199b190, 0x199e350 |
| `roulette_car_idx` | 0x41f1a93 | 2 | 0x3afe6b0, 0x3b06dd0 |

## Cafe/menus

| Texto | Dirección texto | Referencias | Funciones que lo usan |
|---|---|---|---|
| `conversationgtcafe_` | 0x3f695b6 | 2 | 0x10f6460 |
| `GTGameSystem::Dashboard::CafeAchievementProgress` | 0x3d6db81 | 1 | 0x490180 |
| `GTGameSystem::PlayerStatus::QuestMenuBookCompleteEvent` | 0x3d7961f | 1 | 0x504d80 |
| `quest_menu_book_complete` | 0x3d79b00 | 1 | 0x5014d0 |
| `GTDataModelingSystem::ConversationGTCafe` | 0x3f694be | 1 | 0x10f6460 |
| `GTDataModelingSystem::ConversationGTCafeHeader` | 0x3f694e7 | 1 | 0x10f6460 |
| `GTDataModelingSystem::ConversationGTCafeUtil` | 0x3f69516 | 1 | 0x10f6460 |
| `GTDataModelingSystem::ConversationGTCafeMsg` | 0x3f69558 | 1 | 0x10f6460 |
| `GTDataModelingSystem::ConversationGTCafeMsgHeader` | 0x3f69584 | 1 | 0x10f6460 |
| `GTDataModelingSystem::ConversationGTCafeMsgJoined` | 0x3f695e1 | 1 | 0x10f6460 |
| `GTDataModelingSystem::ConversationGTCafeMsgUtil` | 0x3f69613 | 1 | 0x10f6460 |
| `GTDataModelingSystem::GTCafeMenuMessages` | 0x3f6e6a8 | 1 | 0x1148880 |
| `GTDataModelingSystem::GTCafeMenuMessagesHeader` | 0x3f6e6d1 | 1 | 0x1148880 |
| `GTDataModelingSystem::GTCafeMenuMessagesUtil` | 0x3f6e700 | 1 | 0x1148880 |
| `CafeCode_` | 0x3f6e72d | 1 | 0x1148880 |
| `GTDataModelingSystem::GTCafeMessages` | 0x3f6e737 | 1 | 0x1148880 |
| `GTDataModelingSystem::GTCafeMessagesHeader` | 0x3f6e75c | 1 | 0x1148880 |
| `GTDataModelingSystem::GTCafeMessagesUtil` | 0x3f6e787 | 1 | 0x1148880 |
| `GTDataModelingSystem::MenuBookRace` | 0x3f713a4 | 1 | 0x117f0d0 |
| `GTDataModelingSystem::MenuBookRaceHeader` | 0x3f713c7 | 1 | 0x117f0d0 |
| `GTDataModelingSystem::MenuBookRaceUtil` | 0x3f716d0 | 1 | 0x11880a0 |
| `MenubookNumber_` | 0x3f75a9c | 1 | 0x11ce9d0 |
| `MenubookStartMsg_` | 0x3f75adf | 1 | 0x11ce9d0 |
| `GTDataModelingSystem::ConversationGTCafe*` | 0x3f98b13 | 1 | 0x1519080 |
| `GTDataModelingSystem::ConversationGTCafeHeader*` | 0x3f98b3d | 1 | 0x1519080 |
| `GTDataModelingSystem::ConversationGTCafeMsg*` | 0x3f98b6d | 1 | 0x1519080 |
| `GTDataModelingSystem::ConversationGTCafeMsgHeader*` | 0x3f98b9a | 1 | 0x1519080 |
| `GTDataModelingSystem::ConversationGTCafeMsgJoined*` | 0x3f98bcd | 1 | 0x1519080 |
| `GTDataModelingSystem::GTCafeMenuMessages*` | 0x3f99a99 | 1 | 0x1519080 |
| `GTDataModelingSystem::GTCafeMenuMessagesHeader*` | 0x3f99ac3 | 1 | 0x1519080 |
| `GTDataModelingSystem::GTCafeMessages*` | 0x3f99af3 | 1 | 0x1519080 |
| `GTDataModelingSystem::GTCafeMessagesHeader*` | 0x3f99b19 | 1 | 0x1519080 |
| `GTDataModelingSystem::MenuBookRace*` | 0x3f9a9e1 | 1 | 0x1519080 |
| `GTDataModelingSystem::MenuBookRaceHeader*` | 0x3f9aa05 | 1 | 0x1519080 |
| `GTDataModelingSystem::eConversationGTCafe` | 0x3fe6c96 | 1 | 0x168d200 |
| `GTDataModelingSystem::eConversationGTCafeMsg` | 0x3fe6cc0 | 1 | 0x168d200 |
| `GTDataModelingSystem::eGTCafeMenuMessages` | 0x4009cf7 | 1 | 0x168fff0 |
| `GTDataModelingSystem::eGTCafeMessages` | 0x4009d21 | 1 | 0x168fff0 |
| `GTDataModelingSystem::eMenuBookRace` | 0x40db98e | 1 | 0x16962d0 |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\include\gtengine/dms/generat` | 0x41a50e7 | 1 | 0x26822c0 |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\include\gtengine/dms/generat` | 0x41a7e29 | 1 | 0x268a000 |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\include\gtengine/dms/generat` | 0x41a86c4 | 1 | 0x268b750 |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\include\gtengine/dms/generat` | 0x41a8986 | 1 | 0x268bf00 |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\gtengine\include\gtengine/dms/generat` | 0x41a89ee | 1 | 0x268c010 |
| `GWM_RETURN_TO_CAFE` | 0x41f22d9 | 1 | 0x3bab830 |
| `N12GTGameSystem12PlayerStatus26QuestMenuBookCompleteEventE` | 0x4677c28 | 1 | 0x3b56e60 |

## Eventos/carreras

| Texto | Dirección texto | Referencias | Funciones que lo usan |
|---|---|---|---|
| `Championship` | 0x3e43daa | 16 | 0x13e13d0, 0x2ff67b0, 0x2ff9f50, 0x30088f0, 0x300ad90, 0x30100e0 … |
| `championship_title` | 0x3d7b5f6 | 11 | 0x531b60, 0x135a720, 0x2ffb6c0, 0x2fff2f0, 0x2fffd10, 0x3004c90 … |
| `license` | 0x3d978e5 | 10 | 0x645c90, 0x13a5b00, 0x144fbb0, 0x2a654e0, 0x31d2130, 0x31d2340 … |
| `special_championship` | 0x41d61f0 | 7 | 0x135a720, 0x2ffb6c0, 0x2fff2f0, 0x2fffd10, 0x3004c90 |
| `use_championship_mps_scheduler` | 0x41d7529 | 7 | 0x31138d0, 0x3113b30, 0x3113d10, 0x3113ff0 |
| `championship_mps_scheduler` | 0x41d74c8 | 6 | 0x31138d0, 0x3113b30, 0x3113d10, 0x3113ff0 |
| `https://static.{stage}.{base_domain}/championship` | 0x41d638f | 5 | 0x300ad90, 0x3018d00, 0x301a010, 0x301dbf0, 0x3026f90 |
| `licenseLevel_` | 0x3d7b20d | 4 | 0x531b60, 0x1953890, 0x19541a0 |
| `required_license_level_` | 0x3d8fbab | 4 | 0x5f7c50, 0x1136270, 0x3a863b0 |
| `FSDeviceEnumeratorImpl::EnumerateInstance IsPlayStationLicensed true!` | 0x3e5957d | 4 | 0xd55310 |
| `isPlayingChampionship_` | 0x4162a35 | 4 | 0x1305cc0, 0x19514f0, 0x19517f0 |
| `currentChampionshipRound_` | 0x4162a4c | 4 | 0x1305cc0, 0x19514f0, 0x19517f0 |
| `championshipRankingsList_` | 0x4162a66 | 4 | 0x1305cc0, 0x19514f0, 0x19517f0 |
| `championshipEntryMax_` | 0x4162a80 | 4 | 0x1305cc0, 0x19514f0, 0x19517f0 |
| `championshipFolderId_` | 0x4162a96 | 4 | 0x1305cc0, 0x19514f0, 0x19517f0 |
| `championships_` | 0x4162aea | 4 | 0x130d130, 0x1952450, 0x195270a |
| `PDIEXT::SOUND::LicenseType` | 0x3e42a1d | 3 | 0xbe7d20, 0x16a7050, 0x2a654e0 |
| `GTParameter::LicenseParameter` | 0x3f8d338 | 3 | 0x13d5b30, 0x13f4520 |
| `licenseAllBronzeLevelList_` | 0x4161fbd | 3 | 0x193d950, 0x193de38 |
| `licenseAllGoldLevelList_` | 0x4161fd8 | 3 | 0x193d950, 0x193de38 |
| `lastChampionshipResult_` | 0x4162b69 | 3 | 0x1953890, 0x19541a0 |
| `championshipContext_` | 0x4162b81 | 3 | 0x1953890, 0x19541a0 |
| `GTParameter::MLicenseCondition` | 0x3d61bbc | 2 | 0x431440, 0xfe06f0 |
| `GTParameter::MLicenseParameter` | 0x3d61bfc | 2 | 0x431440, 0xfe06f0 |
| `GTParameter::MOnlineChampionshipParameter` | 0x3d61c39 | 2 | 0x431440, 0xfe06f0 |
| `vegas::championship::EnterLeagueRequest` | 0x3d62336 | 2 | 0x431440, 0x69a8a0 |
| `vegas::championship::GetEntryStatusRequest` | 0x3d6235e | 2 | 0x431440, 0x69a8a0 |
| `vegas::championship::GetFriendRankingRequest` | 0x3d62389 | 2 | 0x431440, 0x69a8a0 |
| `vegas::championship::GetLeagueEntryRequest` | 0x3d623b6 | 2 | 0x431440, 0x69a8a0 |
| `vegas::championship::GetPrizeResultRequest` | 0x3d623e1 | 2 | 0x431440, 0x6a72e0 |
| `vegas::championship::GetRegistrationInfoRequest` | 0x3d6240c | 2 | 0x431440, 0x6c6590 |
| `vegas::championship::GetSeasonListRequest` | 0x3d6243c | 2 | 0x431440, 0x6c6590 |
| `vegas::championship::GetUserRankListRequest` | 0x3d62466 | 2 | 0x431440, 0x6d3e20 |
| `vegas::championship::SportUser` | 0x3d62704 | 2 | 0x431440, 0xfe06f0 |
| `vegas::championship::MatchingRegionId` | 0x3d63cac | 2 | 0x431440, 0xfe06f0 |
| `championship_` | 0x3d80e7b | 2 | 0x573890 |
| `MinimumLicense` | 0x3d92ecf | 2 | 0x6087a0, 0x13b6840 |
| `license_result` | 0x3d959de | 2 | 0x62ad70, 0x14464b0 |
| `GTRaceSubMode::LicenseResult` | 0x3d95a2f | 2 | 0x62ad70, 0x14464b0 |
| `vegas::championship::GetCountryUserRankingRequest` | 0x3d9a21d | 2 | 0x680570, 0x14ca060 |
| `vegas::championship::GetLocalUserRankingRequest` | 0x3d9a24f | 2 | 0x680570, 0x14ca060 |
| `vegas::championship::GetManufacturerRankingRequest` | 0x3d9a27f | 2 | 0x680570, 0x14ca060 |
| `vegas::championship::GetManufacturerUserRankingRequest` | 0x3d9a2b2 | 2 | 0x680570, 0x14ca060 |
| `vegas::championship::GetRegionUserRankingRequest` | 0x3d9a2e9 | 2 | 0x680570, 0x14ca060 |
| `GTDataModelingSystem::QuestChampionship*` | 0x3db255a | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::QuestChampionshipHeader*` | 0x3db2583 | 2 | 0x90c2b0, 0x15290f0 |
| `GTDataModelingSystem::WMChampionship*` | 0x3db42d6 | 2 | 0x90c2b0, 0x1539340 |
| `GTDataModelingSystem::WMChampionshipHeader*` | 0x3db42fc | 2 | 0x90c2b0, 0x1539340 |
| `std::shared_ptr<GTParameter::LicenseParameter>` | 0x3dcec25 | 2 | 0x9ac730, 0x1572a80 |
| `std::vector<GTGame::UserData::ChampionshipRankingType>` | 0x3dd4ec7 | 2 | 0x9eda40, 0x15c1350 |
| `std::vector<GTGame::UserData::ChampionshipRankingsType>` | 0x3dd4efe | 2 | 0x9eda40, 0x15c1350 |
| `std::vector<GTGameSystem::Vegas::championship::ChampionshipUser>` | 0x3de051e | 2 | 0xa573e0, 0x15d4770 |
| `std::vector<GTGameSystem::Vegas::championship::Manufacturer>` | 0x3de055f | 2 | 0xa573e0, 0x15d4770 |
| `std::vector<GTGameSystem::Vegas::championship::Point>` | 0x3de059c | 2 | 0xa573e0, 0x15d4770 |
| `std::vector<GTGameSystem::Vegas::championship::PrizeData>` | 0x3de05d2 | 2 | 0xa573e0, 0x15d4770 |
| `std::vector<GTGameSystem::Vegas::championship::PrizeDataSetting>` | 0x3de060c | 2 | 0xa573e0, 0x15d4770 |
| `std::vector<GTGameSystem::Vegas::championship::Season>` | 0x3de064d | 2 | 0xa573e0, 0x15d4770 |
| `std::vector<GTGameSystem::Vegas::championship::SeasonChampionshipUserRank>` | 0x3de0684 | 2 | 0xa573e0, 0x15d4770 |
| `std::vector<GTGame::UserData::ChampionshipRankingType>::iterator` | 0x3df9e90 | 2 | 0xb609e0, 0x1653090 |
| `std::vector<GTGame::UserData::ChampionshipRankingsType>::iterator` | 0x3df9ed1 | 2 | 0xb609e0, 0x1653090 |

## Errores de red

| Texto | Dirección texto | Referencias | Funciones que lo usan |
|---|---|---|---|
| `Failed to read waveform data (%d-%d(%d))` | 0x41cc7ad | 16 | 0x2d7d390, 0x2d7ec70 |
| `HTimeout` | 0x41d3172 | 14 | 0x2db4bd0, 0x2db5f00, 0x2db67f0, 0x2db6950, 0x2db6a00, 0x2e5b5b0 … |
| `C:\w\label\pkg-1-tokyo\src\gt7\maintenance\adhoc\include\h_timeout.h` | 0x41cdc0b | 12 | 0x2db4bd0, 0x2db5f00, 0x2db67f0, 0x2db6950, 0x2db6a00 |
| `onTimeOut` | 0x4168508 | 9 | 0xf88500, 0x1abf410, 0x1ad8ac0, 0x1b5a970, 0x1b691a0, 0x1b934a0 … |
| `Failed to read ptrmap key=%d` | 0x41879dd | 7 | 0x2092550, 0x2122fe0, 0x2123570 |
| `Failed to sceAudio3dObjectReserve (result=%X,handle=%X)` | 0x41cca2f | 5 | 0x2d7fd00, 0x2d80a30, 0x2d80b60 |
| `Failed to read streaming data (%d,%lld-%lld(%d)->%p)` | 0x41c8c9c | 4 | 0x2d33870, 0x2d34490 |
| `Failed to sceAudio3dObjectUnreserve (result=%X,handle=%X)` | 0x41cca68 | 4 | 0x2d7fd00, 0x2d80d30, 0x2d80de0 |
| `timeout` | 0x41f5fa9 | 4 | 0x20d6fc0, 0x3318dc0, 0x3319270, 0x3d3fec0 |
| `timeout_sec` | 0x417fc89 | 3 | 0x1f81590, 0x1f9a800, 0x1f9e4d0 |
| `vegas.uploader.request_timeout` | 0x41d8f0f | 3 | 0x32257e0, 0x3225930, 0x3225970 |
| `vegas.downloader.request_timeout` | 0x41d8f2e | 3 | 0x3225a60, 0x3225bb0, 0x3225bf0 |
| `connectTimeout_` | 0x3d98907 | 2 | 0x657570, 0x14ca060 |
| `requestTimeout_` | 0x3d98917 | 2 | 0x657570, 0x14ca060 |
| `ERROR: Failed to send command to comeback as T500RS.` | 0x3e55290 | 2 | 0xd372b0, 0xd503b0 |
| `busy_timeout` | 0x41896a6 | 2 | 0x20d6fc0 |
| `Failed to read container (%d,%zu!=%zu)` | 0x41c8cf4 | 2 | 0x2d33870 |
| `Failed to calculate matrix (%d,%lld->%d,%lld,%d)` | 0x41c9e7a | 2 | 0x2cfd6b0, 0x2d50fa0 |
| `Failed to sceAudio3dObjectSetAttributes (result=0x%X,handle=0x%X)` | 0x41ccaa3 | 2 | 0x2d80ea0, 0x2d811f0 |
| `Timeout` | 0x3e439fc | 1 | 0x2e5b390 |
| `FSThreadOutputHandler::Run Timeout.` | 0x3e5ad90 | 1 | 0xd62f50 |
| `FSThreadFFBCommand::Run Timeout.` | 0x3e610f2 | 1 | 0xda4230 |
| `FSThreadFFBFullForceCommand::Run Timeout.` | 0x3e61b3d | 1 | 0xda66c0 |
| `failed to allocate memory for an instance of GnmTextureGen! buffer size needed w` | 0x3e66862 | 1 | 0xdc6330 |
| `failed to allocate memory for rawData! rawSize was %u` | 0x3e669d4 | 1 | 0xdc6730 |
| `failed to allocate memory for image! buffer size needed  was 0x%I64X` | 0x3e66ab1 | 1 | 0xdc6480 |
| `setTimeout` | 0x4166393 | 1 | 0x1b32200 |
| `addTimeout` | 0x416639e | 1 | 0x1b32200 |
| `removeTimeout` | 0x41663a9 | 1 | 0x1b32200 |
| `clearTimeout` | 0x41663b7 | 1 | 0x1b32200 |
| `setTimeOut` | 0x41663c4 | 1 | 0x1b32200 |
| `addTimeOut` | 0x41663cf | 1 | 0x1b32200 |
| `removeTimeOut` | 0x41663da | 1 | 0x1b32200 |
| `clearTimeOut` | 0x41663e8 | 1 | 0x1b32200 |
| `Failed to open tmp_replay.` | 0x417fe9e | 1 | 0x1f913e0 |
| `failed to get page %d` | 0x4187970 | 1 | 0x2122fe0 |
| `***WARNING***: timeout loding slot: %d` | 0x418c62a | 1 | 0x21de630 |
| `failed to be racer!` | 0x4191301 | 1 | 0x226c8e0 |
| `waiting timeout for local slot id provide...` | 0x41952c8 | 1 | 0x22d1940 |
| `failed to register a object type: %s` | 0x4195984 | 1 | 0x22d6b60 |
| `Failed to connect to the host!` | 0x4195bda | 1 | 0x22d6130 |
| `RaceNetworkCom: Failed to connect to the host. [%d, %d]` | 0x4195c17 | 1 | 0x22d62e0 |
| `RaceNetworkCom: Connect failed. TIMEOUT!` | 0x4195c4f | 1 | 0x22d62e0 |
| `ReadyToJoin failed. TIMEOUT!` | 0x4195c97 | 1 | 0x22d6450 |
| `OpList failed to instantiate.` | 0x41b53a6 | 1 | 0x2b19890 |
| `WARNING: onFlushOpList failed to execute.` | 0x41b53c5 | 1 | 0x2b19890 |
| `Failed to create invertible rotation matrix!` | 0x41b8fac | 1 | 0x2b66be0 |
| `Failed to invert` | 0x41b9351 | 1 | 0x2b679e0 |
| `WARNING: failed to allocate a %ix%i atlas. Some paths will not be drawn.` | 0x41becb0 | 1 | 0x2c4e6f0 |
| `WARNING: failed to allocate CCPR index buffer. No paths will be drawn.` | 0x41bf1ea | 1 | 0x2c52b40 |
| `WARNING: failed to allocate CCPR vertex buffer. No paths will be drawn.` | 0x41bf232 | 1 | 0x2c52b40 |
| `WARNING: failed to allocate CCPR instance buffer. No paths will be drawn.` | 0x41bf27b | 1 | 0x2c52b40 |
| `WARNING: failed to allocate GPU buffers for CCPR. No paths will be drawn.` | 0x41bf2c6 | 1 | 0x2c531a0 |
| `Failed to set IR data address (%d.%d.%s,%p)` | 0x41c7217 | 1 | 0x2d004f0 |
| `Failed to set IR data size (%d.%d.%s,%zu)` | 0x41c7244 | 1 | 0x2d004f0 |
| `Failed to set FX value (%d.%d.%s,%p)` | 0x41c726f | 1 | 0x2d004f0 |
| `Failed to allocate channel layouts buffer (%zu)` | 0x41c74ef | 1 | 0x2d0a6d0 |
| `Failed to allocate parameter buffer (%zu)` | 0x41c7575 | 1 | 0x2d0eee0 |
| `Failed to allocate mixer parameter buffer (%zu)` | 0x41c75c4 | 1 | 0x2d0a6d0 |
| `Failed to add a stream section` | 0x41c7648 | 1 | 0x2d0a6d0 |

## API del servidor 'vegas' (666 tipos encontrados)

```
vegas::activity::Activity
vegas::activity::ActivityBase
vegas::activity::ActivityListResponse
vegas::activity::CommentOpen
vegas::activity::CommentRequest
vegas::activity::CommentResponse
vegas::activity::DeleteRequest
vegas::activity::GetListRequest
vegas::activity::HiddenList
vegas::activity::Item
vegas::activity::NewsFeedRequest
vegas::activity::Type
vegas::activity::Ugc
vegas::activity::User
vegas::analytics::ClientError
vegas::analytics::LogMetadata
vegas::analytics::LogMetadataType
vegas::analytics::RegisterClientLogRequest
vegas::analytics::ReportErrorCode
vegas::analytics::ReportErrorCodeRequest
vegas::analytics::ReportErrorRequest
vegas::analytics::SendActionLogRequest
vegas::api::ErrorCode
vegas::auth::AuthToken
vegas::auth::GetTokenRequest
vegas::auth::GetTokenResponse
vegas::auth::GetUserInfoResponse
vegas::auth::RuntimeInfo
vegas::auth::ServerMessageTokenRevoked
vegas::auth::SignInNotice
vegas::auth::SignInNotices
vegas::auth::SignInRequest
vegas::auth::SignInResponse
vegas::auth::SignInResult
vegas::auth::SignOutRequest
vegas::auth::TokenRevokedCause
vegas::auth::UpdatePsnTokenRequest
vegas::auth::User
vegas::auth::UserIdentity
vegas::auth_private::RuntimeInfo
vegas::championship::ChampionshipUser
vegas::championship::ChampionshipUserRank
vegas::championship::ChampionshipUsers
vegas::championship::Color
vegas::championship::EnterLeagueRequest
vegas::championship::EntryStatus
vegas::championship::FriendRanking
vegas::championship::GetCountryUserRankingRequest
vegas::championship::GetEntryStatusRequest
vegas::championship::GetEntryStatusResponse
vegas::championship::GetEntryStatusResult
vegas::championship::GetFriendRankingRequest
vegas::championship::GetFriendRankingResponse
vegas::championship::GetLeagueEntryRequest
vegas::championship::GetLeagueEntryResponse
vegas::championship::GetLocalUserRankingRequest
vegas::championship::GetManufacturerRankingRequest
vegas::championship::GetManufacturerRankingResponse
vegas::championship::GetManufacturerUserRankingRequest
vegas::championship::GetMyRankRequest
vegas::championship::GetMyRankResponse
vegas::championship::GetPrizeResultRequest
vegas::championship::GetPrizeResultResponse
vegas::championship::GetRankScope
vegas::championship::GetRegionUserRankingRequest
vegas::championship::GetRegistrationInfoRequest
vegas::championship::GetRegistrationInfoResponse
vegas::championship::GetSeasonListRequest
vegas::championship::GetSeasonListResponse
vegas::championship::GetUserRankListRequest
vegas::championship::GetUserRankListResponse
vegas::championship::GetUserRankingResponse
vegas::championship::HorsePower
vegas::championship::LeagueEntry
vegas::championship::Manufacturer
vegas::championship::ManufacturerRanking
vegas::championship::ManufacturerTermType
vegas::championship::MatchingRegionId
vegas::championship::PerformancePoint
vegas::championship::Point
vegas::championship::Points
vegas::championship::PrizeData
vegas::championship::PrizeDataSetting
vegas::championship::PrizeResult
vegas::championship::PrizeSettings
vegas::championship::PrizeTable
vegas::championship::PrizeTableSetting
vegas::championship::RegistrationInfo
vegas::championship::RegistrationType
vegas::championship::RegulationCars
vegas::championship::Season
vegas::championship::SeasonChampionshipUserRank
vegas::championship::SeasonList
vegas::championship::SeasonListPage
vegas::championship::SeasonRound
vegas::championship::SeasonUserRank
vegas::championship::SpecialChampionship
vegas::championship::SportUser
vegas::championship::TargetSeason
vegas::championship::UserRanking
vegas::client::CachePolicy
vegas::client::ErrorCode
vegas::client::MaintenanceList
vegas::client::RequestOption
vegas::client::downloader
vegas::client::uploader
vegas::collection::AddRequest
vegas::collection::DeleteRequest
vegas::collection::DiscoverUgcType
vegas::collection::GetIDListRequest
vegas::collection::GetIDListResponse
vegas::collection::GetListRequest
vegas::collection::GetListResponse
vegas::collection::TargetUgc
vegas::collection::UgcIDs
vegas::collection::UgcItemsPage
vegas::collection::UgcTags
vegas::common::AccessTokenCustomClaims
vegas::common::AppDetailErrorCode
vegas::common::AuthDetailErrorCode
vegas::common::AuthToken
vegas::common::CaponeAction
vegas::common::ChatMessageType
vegas::common::Comment
vegas::common::DecalMeta
vegas::common::DeviceIdentity
vegas::common::DeviceProperties
vegas::common::DeviceProperty
vegas::common::DirectMessage
vegas::common::DiscoverUgcType
vegas::common::DomainCode
vegas::common::DriverRating
vegas::common::GTcomUserSettings
vegas::common::GroupIDCode
vegas::common::GroupIDs
vegas::common::HandleErrorResponse
vegas::common::HiddenList
vegas::common::Item
vegas::common::LocalizeText
vegas::common::LocalizedStrings
vegas::common::MatchingDetailErrorCode
vegas::common::MatchingRegionId
vegas::common::NpIssuerID
vegas::common::PhotoMeta
vegas::common::PortalDetailErrorCode
vegas::common::ProductBuildInfo
vegas::common::PsnDetailErrorCode
vegas::common::RankingReplayMeta
vegas::common::RefreshTokenClaims
vegas::common::ReplayMeta
vegas::common::ReportWhat
vegas::common::ResourceCode
vegas::common::RoomDetailErrorCode
vegas::common::RuntimeInfo
vegas::common::RuntimePlatformType
vegas::common::RuntimeUserInfo
vegas::common::SearchUserTerm
vegas::common::SelectionFilter
vegas::common::SportProfile
vegas::common::SportUser
vegas::common::SportUsers
vegas::common::SportsMode
vegas::common::SportsmanshipRating
vegas::common::TokenUse
vegas::common::Ugc
vegas::common::UgcAuthor
vegas::common::UgcItem
vegas::common::UgcItems
vegas::common::UgcItemsPage
vegas::common::UgcKeywords
vegas::common::UgcMeta
vegas::common::UgcScope
vegas::common::UgcStatus
vegas::common::UgcTags
vegas::common::UgcType
vegas::common::User
vegas::common::UserDetailErrorCode
vegas::common::UserIdentity
vegas::common::UserProfile
vegas::common::UserProfiles
vegas::common::UserSettings
vegas::common::UserSettingsAuth
vegas::common::UserSettingsSave
vegas::common::UserSettingsUser
vegas::common::Users
vegas::composite::CheckEulaRequest
vegas::composite::CheckEulaResponse
vegas::composite::CheckEulaResult
vegas::core::ErrorCode
vegas::core::api
vegas::core::filter
vegas::course_record::CourseRecord
vegas::course_record::CourseRecordList
vegas::course_record::DeleteRequest
vegas::course_record::GetListRequest
vegas::course_record::GetListResponse
vegas::course_record::PutRequest
vegas::discover::DiscoverUgcType
vegas::discover::DriverRating
vegas::discover::GetFollowingRequest
vegas::discover::GetHotUsersRequest
vegas::discover::GetHotUsersResponse
vegas::discover::GetSelectionRequest
vegas::discover::GetUgcHotKeywordsRequest
vegas::discover::HotKeywords
vegas::discover::HotUser
vegas::discover::SearchReplayRequest
vegas::discover::SearchReplayResponse
vegas::discover::SearchUgcRequest
vegas::discover::SelectionFilter
vegas::discover::SportsmanshipRating
vegas::discover::Ugc
vegas::discover::UgcItemsPage
vegas::discover::UgcKeywords
vegas::discover::UgcListPage
vegas::discover::UgcSearchCondition
vegas::discover::UgcSearchResponse
vegas::discover::UgcTags
vegas::discover::UgcType
vegas::discover::User
vegas::entitlement::ConsumeRequest
vegas::entitlement::Entitlement
vegas::entitlement::EntitlementItem
vegas::entitlement::EntitlementPackageType
vegas::entitlement::EntitlementReward
vegas::entitlement::EntitlementRewards
vegas::entitlement::GetConsumableListResponse
vegas::entitlement::GetConsumableListResult
vegas::entitlement::GetItemRequest
vegas::entitlement::GetListResponse
vegas::entitlement::GetRewardListRequest
vegas::entitlement::GetRewardListResponse
vegas::entitlement::GetRewardListResult
vegas::event::CalendarEventList
vegas::event::CalendarList
vegas::event::Event
vegas::event::EventCalendar
vegas::event::EventFolder
vegas::event::EventIDs
vegas::event::EventList
vegas::event::FolderEventList
vegas::event::GetCalendarListRequest
vegas::event::GetCalendarListResponse
vegas::event::GetFolderRequest
vegas::event::GetFolderResponse
vegas::event::MatchingRegionId
vegas::file::GetUploadURLRequest
vegas::file::GetUploadURLResponse
vegas::file::UploadType
vegas::gtnow::Article
vegas::gtnow::Command
vegas::gtnow::Commands
vegas::gtnow::GameEvent
vegas::gtnow::GameEventType
vegas::gtnow::GameEvents
vegas::gtnow::GetListResponse
vegas::gtnow::GetStaticRequest
vegas::gtnow::LivePanel
vegas::gtnow::LivePanelDisplayPeriod
vegas::gtnow::LivePanels
vegas::gtnow::MapBonusParams
vegas::gtnow::MapViewDecorationParams
vegas::gtnow::NowType
vegas::gtnow::Panel
vegas::gtnow::PanelType
vegas::gtnow::Panels
vegas::gtnow::PavilionTipsMessageParams
vegas::gtnow::Platforms
vegas::gtnow::RuntimePlatformType
vegas::gtnow::Top
vegas::item::Comment
vegas::item::DeleteCommentRequest
vegas::item::DeleteLikeRequest
vegas::item::GetActedFriendsRequest
vegas::item::GetActedFriendsResponse
vegas::item::GetActedFriendsResult
vegas::item::GetCommentListRequest
vegas::item::GetCommentListResponse
vegas::item::GetItemRequest
vegas::item::GetItemResponse
vegas::item::GetLikedUsersRequest
vegas::item::GetSharedUsersRequest
vegas::item::Item
vegas::item::PostCommentRequest
vegas::item::PostLikeRequest
vegas::item::PostShareRequest
vegas::item::TargetItem
vegas::item::TargetItemPage
vegas::item::Users
vegas::item::UsersPage
vegas::item::UsersPageResponse
vegas::matching::EnterEventRequest
vegas::matching::EnterQuickRequest
vegas::matching::EnterResult
vegas::matching::EntryEventDebugOption
vegas::matching::EntryQuickDebugOption
vegas::matching::EntryResponse
vegas::matching::HostPriorityInfo
vegas::matching::Member
vegas::matching::ReadyRequest
vegas::matching::ServerMessageMatched
vegas::matching::SportUser
vegas::milestone::GetRequest
vegas::milestone::GetResponse
vegas::milestone::Milestone
vegas::milestone::MilestoneValue
vegas::milestone::PostRequest
vegas::milestone::PostResponse
vegas::multiplay::CreateMatchRequest
vegas::multiplay::CreateMatchResponse
vegas::multiplay::CreateMatchResult
vegas::multiplay::CreateSessionConfig
vegas::multiplay::CreateSessionRequest
vegas::multiplay::CreateSessionResponse
vegas::multiplay::CreateTeamMatchRequest
vegas::multiplay::DriverRating
vegas::multiplay::GetMpsInstanceRequest
vegas::multiplay::GetMpsInstanceResponse
vegas::multiplay::GetMrttInstanceListResponse
vegas::multiplay::GetMrttInstanceResponse
vegas::multiplay::GetNetReplayRequest
vegas::multiplay::GetNetReplayResponse
vegas::multiplay::LeaveMatchReason
vegas::multiplay::LeaveMatchRequest
vegas::multiplay::LeaveMatchUser
vegas::multiplay::MatchPlayerReviewEligibility
vegas::multiplay::MatchResultTeam
vegas::multiplay::MatchResultTeamMember
vegas::multiplay::MatchResultUser
vegas::multiplay::MatchTeam
vegas::multiplay::MatchingRegionId
vegas::multiplay::MpsInstance
vegas::multiplay::NetReplay
vegas::multiplay::ReportMatchResultRequest
vegas::multiplay::ReportTeamMatchResultRequest
vegas::multiplay::SearchNetReplayRequest
vegas::multiplay::SearchNetReplayResponse
vegas::multiplay::SearchSessionRequest
vegas::multiplay::SearchSessionResponse
vegas::multiplay::Session
vegas::multiplay::SportsmanshipRating
vegas::multiplay_private::ChangeInstanceStatusRequest
vegas::multiplay_private::CollectEfsDestination
vegas::multiplay_private::CollectEfsRequest
vegas::multiplay_private::CollectEfsSource
vegas::multiplay_private::Config
vegas::multiplay_private::CourseInfo
vegas::multiplay_private::DriverRating
vegas::multiplay_private::GetMpsConfigRequest
vegas::multiplay_private::GetMpsConfigResponse
vegas::multiplay_private::GetRegionIDResult
vegas::multiplay_private::Incident
vegas::multiplay_private::IncidentReason
vegas::multiplay_private::IncidentSlot
vegas::multiplay_private::LaunchInstanceRequest
vegas::multiplay_private::LiveTimingEntry
vegas::multiplay_private::LiveTimingEntryEvent
vegas::multiplay_private::LiveTimingInfo
vegas::multiplay_private::LiveTimingStats
vegas::multiplay_private::LiveTimingStatsEvent
vegas::multiplay_private::LiveTimingStatsUpdate
vegas::multiplay_private::MatchingRegionId
vegas::multiplay_private::Mps
vegas::multiplay_private::MpsAttributes
vegas::multiplay_private::MpsConfig
vegas::multiplay_private::MpsConfigBody
vegas::multiplay_private::MpsConfigMeta
vegas::multiplay_private::MpsConfigRaw
vegas::multiplay_private::MpsDetail
vegas::multiplay_private::MpsInstanceStatus
vegas::multiplay_private::MpsSchedulerConfig
vegas::multiplay_private::MpsStatus
vegas::multiplay_private::Mrtt
vegas::multiplay_private::NetReplayConversionStatus
vegas::multiplay_private::NetReplayInfo
vegas::multiplay_private::Position
vegas::multiplay_private::PutResultRequest
vegas::multiplay_private::PutResultResponse
vegas::multiplay_private::RaceSessionType
vegas::multiplay_private::RegisterInstanceRequest
vegas::multiplay_private::RegisterMrttRequest
vegas::multiplay_private::RuntimePlatformType
vegas::multiplay_private::SearchSessionLogRequest
vegas::multiplay_private::SearchSessionLogResponse
vegas::multiplay_private::SessionDetail
vegas::multiplay_private::SessionInfo
vegas::multiplay_private::SessionInfoList
vegas::multiplay_private::SessionResult
vegas::multiplay_private::SessionResultEntry
vegas::multiplay_private::SportRating
vegas::multiplay_private::SportUser
vegas::multiplay_private::SportsmanshipRating
vegas::multiplay_private::TargetSession
vegas::multiplay_private::TerminateInstanceRequest
vegas::multiplay_private::TimedInstanceCount
vegas::multiplay_private::UpdateLiveTimingEntryRequest
vegas::multiplay_private::UpdateLiveTimingStatsRequest
vegas::multiplay_private::UpdateVehiclesRequest
vegas::multiplay_private::UserUpdate
vegas::multiplay_private::VehiclePacket
vegas::notice::ExistsResponse
vegas::notice::GetListResponse
vegas::notice::Notice
vegas::notice::NoticeResult
vegas::notice::NoticeType
vegas::notice::ReadRequest
vegas::notice::TargetDate
vegas::notice::Ugc
vegas::notice::Users
vegas::portal::ConnectRequest
vegas::portal::ConnectResponse
vegas::portal::ConnectResult
vegas::portal::GTcomUserSettings
vegas::portal::LocalizedStrings
vegas::portal::RuntimeInfo
vegas::portal::ServerInfo
vegas::portal::ServerList
vegas::portal::UrlVariables
vegas::ranking::GetLineReplayRequest
vegas::ranking::GetListFriendRequest
vegas::ranking::GetListRequest
vegas::ranking::GetMyRecordRequest
vegas::ranking::GetMyRecordResponse
vegas::ranking::GetRecordCountRequest
vegas::ranking::GetRequest
vegas::ranking::GetTimeTrialResultRequest
vegas::ranking::GetTimeTrialResultResponse
vegas::ranking::KokutaiBoardIDSuffix
vegas::ranking::PutRequest
vegas::ranking::PutResponse
vegas::ranking::PutResult
vegas::ranking::Ranking
vegas::ranking::RankingListResponse
vegas::ranking::RankingRecordCountResponse
vegas::ranking::RankingResponse
vegas::ranking::RankingStats
vegas::ranking::Record
vegas::ranking::RecordCount
vegas::ranking::SportUser
vegas::ranking::TimeTrialMedal
vegas::ranking::TimeTrialResult
vegas::report::ReportReasonID
vegas::report::ReportWhat
vegas::report::SendRequest
vegas::reward::GetListRequest
vegas::reward::GetListResponse
vegas::reward::GetListResult
vegas::reward::GetRewardItemRequest
vegas::reward::GetRewardItemResponse
vegas::reward::Reward
vegas::reward::RewardItem
vegas::reward::Rewards
vegas::room::ChatMessageType
vegas::room::ChatRequest
vegas::room::CreateRequest
vegas::room::CreateResponse
vegas::room::DeleteRequest
vegas::room::DeleteResponse
vegas::room::DeleteResult
vegas::room::EnterPlaceRequest
vegas::room::EnterPlaceResponse
vegas::room::EnterPlaceResult
vegas::room::FolderIDs
vegas::room::GetDetailRequest
vegas::room::GetDetailResponse
vegas::room::GetMembersRequest
vegas::room::GetMembersResponse
vegas::room::GetMembersResult
vegas::room::GetPlaceFoldersRequest
vegas::room::GetPlaceFoldersResponse
vegas::room::GetPlaceFoldersResult
vegas::room::HeartbeatRequest
vegas::room::HiddenList
vegas::room::LeavePlaceRequest
vegas::room::ListPlaceEventRequest
vegas::room::ListPlaceEventResponse
vegas::room::ListPlaceEventResult
vegas::room::OpenPlaceRequest
vegas::room::Place
vegas::room::PlaceEvent
vegas::room::PlaceEvents
vegas::room::PlaceFolder
vegas::room::PlaceFolders
vegas::room::Places
vegas::room::PostChatRequest
vegas::room::PostChatResponse
vegas::room::PostChatResult
vegas::room::Room
vegas::room::RoomDetail
vegas::room::RoomMember
vegas::room::RoomMembers
vegas::room::Rooms
vegas::room::RttSamples
vegas::room::SearchPlaceRequest
vegas::room::SearchPlaceResponse
vegas::room::SearchPlaceResult
vegas::room::SearchRequest
vegas::room::SearchResponse
vegas::room::SearchResult
vegas::room::SportUser
vegas::room::TargetRoom
vegas::room::UpdateBlockListRequest
vegas::room::UpdateInfoRequest
vegas::room::UpdateMembersRequest
vegas::room::UpdateTicketRequest
vegas::save::Attrs
vegas::save::EventSettings
vegas::save::GetSaveHistoryResponse
vegas::save::Purpose
vegas::save::PutUpdateDataRequest
vegas::save::SaveData
vegas::save::SaveDataBlob
vegas::save::SaveDataBlobIDMap
vegas::save::SaveDataBlobTagMap
vegas::save::SaveHistory
vegas::save::SaveParams
vegas::save::UpdateBlob
vegas::save::UpdateData
vegas::save::UpdateItem
vegas::save::UpdateItems
vegas::save::UpdateOperator
vegas::server::Config
vegas::server::ConfigBody
vegas::server::ConfigList
vegas::server::GetConfigListResponse
vegas::server::GetConfigRequest
vegas::server::GetConfigResponse
vegas::server::GetInfoResponse
vegas::server::MaintenanceBody
vegas::server::MaintenanceInfo
vegas::server::MaintenanceScope
vegas::server::MaintenanceType
vegas::server::ServerInfo
vegas::server::ServerStatus
vegas::static_file::AvatarSuffixType
vegas::static_file::CarLiverySuffixType
vegas::static_file::CarStyleSuffixType
vegas::static_file::CoverSuffixType
vegas::static_file::DecalSuffixType
vegas::static_file::DriverSuffixType
vegas::static_file::EulaCountryIndex
vegas::static_file::EulaIndex
vegas::static_file::EulaInfo
vegas::static_file::GetDeliveryDataRequest
vegas::static_file::GetDeliveryRawRequest
vegas::static_file::GetEulaIndexRequest
vegas::static_file::HelmetLiverySuffixType
vegas::static_file::PhotoSuffixType
vegas::static_file::PlayerPhotoSuffixType
vegas::static_file::ReplaySuffixType
vegas::static_file::SportHelmetLiverySuffixType
vegas::static_file::SportSuitLiverySuffixType
vegas::static_file::SuitLiverySuffixType
vegas::stats::CarLifeStats
vegas::stats::DailyWorkout
vegas::stats::DriverRating
vegas::stats::DrivingStats
vegas::stats::GTWorldStats
vegas::stats::GamePlayStats
vegas::stats::GetHistoryRequest
vegas::stats::GetHistoryResponse
vegas::stats::GetRequest
vegas::stats::GetResponse
vegas::stats::GetSportRaceRequest
vegas::stats::GetSportRaceResponse
vegas::stats::MedalStats
vegas::stats::OtherStats
vegas::stats::SocialStats
vegas::stats::SportRaceStats
vegas::stats::SportRaceStatsList
vegas::stats::SportRaceStatsType
vegas::stats::SportUser
vegas::stats::SportsModeStats
vegas::stats::SportsmanshipRating
vegas::stats::Stats
vegas::stats::StatsHistory
vegas::stats::UgcCount
vegas::stats::UpdateGamePlayStats
vegas::stats::UpdateRequest
vegas::stats::UserProfileStats
vegas::team_matching::EntryRequest
vegas::team_matching::HostPriorityInfo
vegas::team_matching::MatchingRegionId
vegas::team_matching::Member
vegas::team_matching::PullResponse
vegas::team_matching::PullResult
vegas::team_matching::Room
vegas::team_matching::Team
vegas::team_matching::User
vegas::ugc::AvatarSuffixType
vegas::ugc::CarLiverySuffixType
vegas::ugc::CarStyleSuffixType
vegas::ugc::CoverSuffixType
vegas::ugc::DecalSuffixType
vegas::ugc::DeleteRequest
vegas::ugc::DriverSuffixType
vegas::ugc::ExposeRequest
vegas::ugc::GetListByIDsRequest
vegas::ugc::GetListByIDsResponse
vegas::ugc::GetListRequest
vegas::ugc::GetListResponse
vegas::ugc::GetRequest
vegas::ugc::GetResponse
vegas::ugc::HelmetLiverySuffixType
vegas::ugc::InspectRequest
vegas::ugc::InspectResponse
vegas::ugc::InspectResult
vegas::ugc::InspectResultItem
vegas::ugc::OpenRequest
vegas::ugc::PhotoSuffixType
vegas::ugc::PlayerPhotoSuffixType
vegas::ugc::PreviousUgc
vegas::ugc::PutRequest
vegas::ugc::PutRequestAuthor
vegas::ugc::ReplaySuffixType
vegas::ugc::SportHelmetLiverySuffixType
vegas::ugc::SportSuitLiverySuffixType
vegas::ugc::SuitLiverySuffixType
vegas::ugc::TargetUgc
vegas::ugc::TargetUgcList
vegas::ugc::Ugc
vegas::ugc::UgcItemsPage
vegas::ugc::UgcKeywords
vegas::ugc::UgcList
vegas::ugc::UgcMeta
vegas::ugc::UgcResponse
vegas::ugc::UgcScope
vegas::ugc::UgcTags
vegas::ugc::UgcType
vegas::user::CheckBlockingRequest
vegas::user::CheckFollowingUserRequest
vegas::user::CheckFriendRequest
vegas::user::CheckResponse
vegas::user::ExtendedUserInfo
vegas::user::FollowRequest
vegas::user::GetBlockingRequest
vegas::user::GetExtendedUserInfoResponse
vegas::user::GetFollowerRequest
vegas::user::GetFollowingRequest
vegas::user::GetFriendRequest
vegas::user::GetRequest
vegas::user::GetSportProfileResponse
vegas::user::GetSportUsersRequest
vegas::user::GetSportUsersResponse
vegas::user::GetUserProfileByUserIDRequest
vegas::user::SearchUserCondition
vegas::user::SearchUserProfileRequest
vegas::user::SearchUserRequest
vegas::user::SearchUserResponse
vegas::user::SearchUserResponseResult
vegas::user::SearchUserTerm
vegas::user::SportProfile
vegas::user::SportUsers
vegas::user::TargetUser
vegas::user::TargetUsers
vegas::user::UnfollowRequest
vegas::user::UpdateSportProfileRequest
vegas::user::UpdateUserProfileRequest
vegas::user::UserProfile
vegas::user::UserProfileResponse
vegas::user::UserProfiles
vegas::user::UserProfilesResponse
vegas::user::UserProfilesResponseResult
vegas::user::Users
vegas::user::UsersResponse
vegas::user::UsersResponseResult
```

## Hallazgo: GTGameSystem::UserData::MBatchManagerBehavior (gestor de la partida)

Tabla de métodos expuestos a los scripts del juego (Adhoc) en 0x4c293e8–0x4c29640 (base 0). Cada entrada: puntero a objeto-símbolo en .bss, puntero al nombre, contador.

ClearBuffer, CreateInitialUserData, EnterBatch, Finalize, GetBatchDataTypes, GetEventStatus, GetStatusStr, Initialize, IsBatchEntered, IsBusy, IsDebugSettingEnable, IsDifferentServerData, IsFinished, IsInitialized, IsNewData, IsNoServerHistoryData, IsOffline, IsOnline, IsUseLocalData, IsUseServerData, LeaveBatch

- Los objetos-símbolo (.bss 0x5572fc0–0x5573740) solo se inicializan en 0x1df2a3 (constructor estático); la implementación nativa no está enlazada por puntero directo.
- La vtable de la clase (0x4c293e0) solo tiene destructor y un thunk: el despacho de métodos se hace por otra vía (pendiente).
- Texto "LOCALDATAERROR" (0x3def486) referenciado desde una tabla de datos en 0x50f9ae8.
- Cada inventario de la partida se serializa hacia el servidor con <Clase>::BatchBufferToVegas → vegas::save::UpdateItem: CarColInventoryData, CarDictionaryData, CustomStatusInventoryData, EntitlementInventoryData, EventRecordInventoryData, GarageData, InvitationInventoryData, GiftInventoryData, PaintInventoryData…
