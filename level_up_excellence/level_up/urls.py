from django.urls import path

from level_up import views

urlpatterns =[
    path('',views.login1,name='login1'),
    path('logout',views.logout,name='logout'),
    path('logincode',views.logincode,name='logincode'),
    path('add_fbk_tl/<int:id>',views.add_fbk_tl,name='add_fbk_tl'),
    path('dropdown_add_fbk_tl',views.dropdown_add_fbk_tl,name='dropdown_add_fbk_tl'),
    path('add_add_fbk_tl', views.add_add_fbk_tl, name='add_add_fbk_tl'),

    path('add_hr_t2',views.add_hr_t2,name='add_hr_t2'),
    # path('add_rpt', views.add_rpt, name='add_rpt'),

    path('add_wrk', views.add_wrk, name='add_wrk'),
    path('add_add', views.add_add, name='add_add'),
    path('admin_hom', views.admin_hom, name='admin_hom'),
    path('blok_unblok_tl', views.blok_unblok_tl, name='blok_unblok_tl'),
    path('search_blok_unblok_tl', views.search_blok_unblok_tl, name='search_blok_unblok_tl'),
    path('blok_tl/<int:id>', views.blok_tl, name='blok_tl'),
    path('unblok_tl/<int:id>', views.unblok_tl, name='unblok_tl'),

    path('dropdown_vew_rpt', views.dropdown_vew_rpt, name='dropdown_vew_rpt'),

    path('complaint_send_reply', views.complaint_send_reply, name='complaint_send_reply'),
    path('hr_hom', views.hr_hom, name='hr_hom'),


    path('manage_TL', views.manage_TL, name='manage_TL'),
    path('delete_tl/<int:id>', views.delete_tl, name='delete_tl'),


    path('mang_hr', views.mang_hr, name='mang_hr'),
    path('edit_hr/<int:id>', views.edit_hr, name='edit_hr'),
    path('delete_hr/<int:id>', views.delete_hr, name='delete_hr'),

    path('edit_hr_code', views.edit_hr_code, name='edit_hr_code'),
    path('add_tl', views.add_tl, name='add_tl'),
    path('addtlcode', views.addtlcode, name='addtlcode'),
    path('mang_noti', views.mang_noti, name='mang_noti'),
    path('mang_rept', views.mang_rept, name='mang_rept'),
    path('add_rept', views.add_rept, name='add_rept'),
    path('add_rept_code', views.add_rept_code, name='add_rept_code'),

    path('mang_rept_search', views.mang_rept_search, name='mang_rept_search'),
    path('dele_mang_rept/<int:id>/', views.dele_mang_rept, name='dele_mang_rept'),

    path('mang_wrk', views.mang_wrk, name='mang_wrk'),
    path('search_wrk', views.search_wrk, name='search_wrk'),
    path('mang_wrk_dele/<int:id>', views.mang_wrk_dele, name='mang_wrk_dele'),
    path('edit_mang_wrk/<int:id>', views.edit_mang_wrk, name='edit_mang_wrk'),
    path('edit_mang_wrk_code', views.edit_mang_wrk_code, name='edit_mang_wrk_code'),

    path('addhrcode', views.addhrcode, name='addhrcode'),
    path('delete_noti/<int:id>', views.delete_noti, name='delete_noti'),
    path('snd_noti', views.snd_noti, name='snd_noti'),

    path('notific2', views.notific2, name='notific2'),
    path('snd_notification', views.snd_notification, name='snd_notification'),
    path('search_hr', views.search_hr, name='search_hr'),
    path('dropdown_wrk_stat', views.dropdown_wrk_stat, name='dropdown_wrk_stat'),


    path('Vew_comp_snd_rplycode', views.Vew_comp_snd_rplycode, name='Vew_comp_snd_rplycode'),
    path('sendreplay/<int:id>', views.sendreplay, name='sendreplay'),
    path('Vew_comp_snd_rply', views.Vew_comp_snd_rply, name='Vew_comp_snd_rply'),
    path('complaint_search', views.complaint_search, name='complaint_search'),

    path('vew_TM', views.vew_TM, name='vew_TM'),
    path('add_vew_TM',views.add_vew_TM, name='add_vew_TM'),
    path('dele_vew_TM/<int:id>', views.dele_vew_TM, name='dele_vew_TM'),

    path('TM_ad', views.TM_ad, name='TM_ad'),
    path('addtmcode', views.addtmcode, name='addtmcode'),
    path('editvew_TM/<int:id>', views.editvew_TM, name='editvew_TM'),

    path('edittmcode', views.edittmcode, name='edittmcode'),

    path('mng_wrk', views.mng_wrk, name='mng_wrk'),
    path('update_report_tl', views.update_report_tl, name='update_report_tl'),
    path('update_report_tlp/<int:id>', views.update_report_tlp, name='update_report_tlp'),
    path('perfom_rept', views.perfom_rept, name='perfom_rept'),
    path('perfom_score', views.perfom_score, name='perfom_score'),

    path('add_wrk', views.add_wrk, name='add_wrk'),
    path('add_works', views.add_works, name='add_works'),
    path('snd_feed', views.snd_feed, name='snd_feed'),

    path('Vew_dubt_tl', views.Vew_dubt_tl, name='Vew_dubt_tl'),
    path('search_Vew_dubt_tl', views.search_Vew_dubt_tl, name='search_Vew_dubt_tl'),

    path('snd_rpy_tl/<int:id>/', views.snd_rpy_tl, name='snd_rpy_tl'),
    path('snd_snd_rpy_tl', views.snd_snd_rpy_tl, name='snd_snd_rpy_tl'),

    # path('edittl',views.edittl,name='edittl'),
    path('edit_TL/<int:id>',views.edit_TL,name='edit_TL'),
    path('edit_TLcode', views.edit_TLcode, name='edit_TLcode'),


    path('send_rply', views.send_rply, name='send_rply'),
    path('tam_lader_hom', views.tam_lader_hom, name='tam_lader_hom'),
    path('updat_wrk_stats', views.updat_wrk_stats, name='updat_wrk_stats'),
    path('search_updat_wrk_stats', views.search_updat_wrk_stats, name='search_updat_wrk_stats'),
    path('updat_stats/<int:id>', views.updat_stats, name='updat_stats'),
    path('updat_statscode', views.updat_statscode, name='updat_statscode'),

    path('vew_noti', views.vew_noti, name='vew_noti'),
    path('noti_search', views.noti_search, name='noti_search'),

    path('vew_rpt', views.vew_rpt, name='vew_rpt'),
    path('vew_wrk_stat', views.vew_wrk_stat, name='vew_wrk_stat'),

    path('vew_wrk', views.vew_wrk, name='vew_wrk'),
    path('vew_wrk_search', views.vew_wrk_search, name='vew_wrk_search'),
    path('edit_hr1',views.edit_hr1,name='edit_hr1'),
    path('add_fbk_tl1', views.add_fbk_tl1, name='add_fbk_tl1'),


    path('assin_tsk_tem', views.assin_tsk_tem, name='assin_tsk_tem'),
    path('add_assin_tsk_tem', views.add_assin_tsk_tem, name='add_assin_tsk_tem'),
    path('add_assin_tsk_temcode', views.add_assin_tsk_temcode, name='add_assin_tsk_temcode'),


    path('blok_unblok_tm', views.blok_unblok_tm, name='blok_unblok_tm'),
    path('search_blok_unblok_tm', views.search_blok_unblok_tm, name='search_blok_unblok_tm'),
    path('blok_tm/<int:id>', views.blok_tm, name='blok_tm'),
    path('unblok_tm/<int:id>', views.unblok_tm, name='unblok_tm'),
    path('snd_rpy_tl2',views.snd_rpy_tl2,name='snd_rpy_tl2'),
    path('edit_TL1',views.edit_TL1,name='edit_TL1'),
    path('edit_mang_wrk1',views.edit_mang_wrk1,name='edit_mang_wrk1'),

    path('snd_compl_vew_rpy',views.snd_compl_vew_rpy,name='snd_compl_vew_rpy'),
    path('tam_mem_hom', views.tam_mem_hom, name='tam_mem_hom'),
    path('veww_dut', views.veww_dut, name='veww_dut'),
    path('vew_notisss', views.vew_notisss, name='vew_notisss'),




    path('login_code',views.login_code,name='login_code'),
    path('send_complaint_app',views.send_complaint_app,name='send_complaint_app'),
    path('reply_app',views.reply_app,name='reply_app'),
    path('view_my_work_app',views.view_my_work_app,name='view_my_work_app'),
    path('view_notification_app',views.view_notification_app,name='view_notification_app'),
    path('view_work_rpt_app',views.view_work_rpt_app,name='view_work_rpt_app'),
    path('tm_update_work',views.tm_update_work,name='tm_update_work'),

]