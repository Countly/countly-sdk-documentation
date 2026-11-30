---
title: "How to Set Up A/B Testing"
id: 22537294124444
url: https://support.countly.com/hc/en-us/articles/22537294124444-How-to-Set-Up-A-B-Testing
section: "Integrating Features"
edited_at: 2026-11-12T08:18:59Z
---

<h2 id="h_01K62A2V75YT37ZSVEYQJF6RQS">What Is A/B Testing?</h2><p>A/B testing feature lets you safely roll out features and optimize the user experience through controlled experiments. Using Remote Config feature under the hood, A/B testing let's you test different app behaviors or appearances across variants, then use the results to make smarter product decisions.</p><p>A/B testing helps you:</p><ul>
<li data-list-item-id="e5d35016406da3b4e137b5911b7c2da35">Optimize user experience by understanding what your users prefer.</li>
<li data-list-item-id="ee8cb347566d26c61cd2234ea280882e9">Validate new features before rolling them out broadly.</li>
<li data-list-item-id="e81931d59abafb4172497815f0138b9e8">Reduce risk by testing changes on a smaller audience before applying them to everyone.</li>
</ul><h2 id="h_01K62A7KA9C4EVX6DHX1PFA15B">Server Side Setup</h2><p> An A/B testing experiment defines: </p><ul>
<li data-list-item-id="e7b0b2de9035a5b4d5ccb01fc91d2b461">Which users will be eligible/targeted (e.g., random split, specific segments, cohorts).</li>
<li data-list-item-id="e81220be7b78ba52eda7bcb2d724b53c4">How many user variants will be used.</li>
<li data-list-item-id="e5fd428b99cc0d21b7fad496f6e3b7082">The goals that will be tracked to measure success.</li>
</ul><p>You can follow <a href="https://support.countly.com/hc/en-us/articles/4416496362393-A-B-Testing#h_01GBDCFNJ0TQKY0CHZPB35J0GG" target="_blank" rel="noopener noreferrer">this guide</a> for detailed steps on creating an experiment. </p><p>A/B Testing works with the help of Remote Config feature. While creating an A/B Testing experiment you will be asked to create a parameter and its variants (its competing values.)</p><p>Let's say now you have created a test with two variants (one is selected as control group) for the parameter <code>button_color</code>; blue (control) and green (variant A.) You can now move on to SDK integration to use those values and make your users participate in the test.</p><figure class="wysiwyg-image"><img style="aspect-ratio: 954/686;" src="https://support.countly.com/hc/article_attachments/22575441142044" alt="image (3).png" width="954" height="686"></figure><h2 id="h_01K62DEWZX01N42XDVT7QXE6A9">SDK Integration</h2><p>Make sure the SDK and SDK version you will use supports the A/B testing and Remote Config features. To configure the SDKs in the simplest manner, you can follow the quick access guide below to start up your A/B testing journey in the SDKs.</p><div class="card-grid">
    <a href="https://support.countly.com/hc/en-us/articles/21729667311388" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-solid fa-gear"></em>
        </div>
        <p class="card-text">Integrating A/B Testing</p>
      </div>
    </a>
  </div><p>The role of the SDK integration is to:</p><p>- <strong>fetch</strong> the Remote Config parameters (like <code>button_color</code>: blue)<br>- <strong>enroll</strong> the user to the experiment</p><p>Eligible users will get a variant of the parameter you have set in the experiment when Remote Config values are fetched by the SDK. Which variant the user will get (blue or green) is determined by the server alone. However if the user should participate (enroll) in the experiment is your decision.</p><p>Enrollment determines whether a user should be participating an experiment with the variant they received. You can enroll directly when the values are fetched or you can enroll any other time you like.</p><p>If you don't enroll an eligible user to an A/B test, that user will not participate in the experiment but will still receive the default parameter value.</p><p>SDK only fetches these values for you. Your app has the responsibility to use it for the desired effect.</p><p>For the full A/B Testing reference, check the SDK documentation of your platform:</p><div class="card-grid three-cols">
    <a href="https://support.countly.com/hc/en-us/articles/360037754031#h_01HC29WSH81A3XXAQ8V2CJBTK6" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-brands fa-android"></em>
        </div>
        <p class="card-text">Android</p>
      </div>
    </a>
    <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNFGGTS0ARF7DBG8AT2S" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-brands fa-swift"></em>
        </div>
        <p class="card-text">Swift</p>
      </div>
    </a>
    <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRC18XJXE2N7R89CT0" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 15 3 C 8.3845336 3 3 8.3845336 3 15 L 3 35 C 3 41.615466 8.3845336 47 15 47 L 35 47 C 41.615466 47 47 41.615466 47 35 L 47 15 C 47 8.3845336 41.615466 3 35 3 L 15 3 z M 15 5 L 35 5 C 40.534534 5 45 9.465466 45 15 L 45 35 C 45 40.534534 40.534534 45 35 45 L 15 45 C 9.4654664 45 5 40.534534 5 35 L 5 15 C 5 9.4654664 9.4654664 5 15 5 z M 11.615234 18.066406 C 10.912234 18.066406 10.394531 18.567563 10.394531 19.226562 C 10.394531 19.876563 10.912234 20.376953 11.615234 20.376953 C 12.318234 20.376953 12.837891 19.876562 12.837891 19.226562 C 12.837891 18.567562 12.318234 18.066406 11.615234 18.066406 z M 22.037109 18.636719 C 18.398109 18.636719 16.113281 21.18525 16.113281 25.28125 C 16.113281 29.36825 18.354109 31.933594 22.037109 31.933594 C 25.711109 31.933594 27.943359 29.35925 27.943359 25.28125 C 27.943359 21.19425 25.693109 18.637719 22.037109 18.636719 z M 34.966797 18.636719 C 32.198797 18.636719 30.351562 20.139437 30.351562 22.398438 C 30.351562 24.261437 31.397406 25.37025 33.691406 25.90625 L 35.326172 26.302734 C 37.005172 26.697734 37.744141 27.277141 37.744141 28.244141 C 37.744141 29.369141 36.583953 30.185547 35.001953 30.185547 C 33.306858 30.185547 32.128927 29.421639 31.960938 28.21875 L 30.007812 28.21875 C 30.148813 30.48675 32.037609 31.935547 34.849609 31.935547 C 37.855609 31.935547 39.736328 30.416234 39.736328 27.990234 C 39.736328 26.083234 38.6645 25.027875 36.0625 24.421875 L 34.666016 24.078125 C 33.014016 23.691125 32.345703 23.172578 32.345703 22.267578 C 32.345703 21.124578 33.383453 20.378906 34.939453 20.378906 C 36.416453 20.378906 37.434141 21.106391 37.619141 22.275391 L 39.535156 22.275391 C 39.421156 20.139391 37.541797 18.636719 34.966797 18.636719 z M 22.037109 20.472656 C 24.446109 20.472656 25.931641 22.33725 25.931641 25.28125 C 25.931641 28.20725 24.445109 30.097656 22.037109 30.097656 C 19.603109 30.097656 18.126953 28.20825 18.126953 25.28125 C 18.126953 22.33725 19.646109 20.473656 22.037109 20.472656 z M 10.675781 22.056641 L 10.675781 31.626953 L 12.556641 31.626953 L 12.556641 22.056641 L 10.675781 22.056641 z"></path></svg>
        </div>
        <p class="card-text">iOS</p>
      </div>
    </a>
    <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438D3D1TEAHTRB8TG1M" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-brands fa-js"></em>
        </div>
        <p class="card-text">Web</p>
      </div>
    </a>
    <a href="https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ6KZKGR0NMP6QM2JW6" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 50 50" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" d="M 27 3 A 1.0001 1.0001 0 0 0 26.292969 3.2929688 L 5.2929688 24.292969 A 1.0001 1.0001 0 0 0 5.2929688 25.707031 L 11.292969 31.707031 A 1.0001 1.0001 0 0 0 12.707031 31.707031 L 39.707031 4.7070312 A 1.0001 1.0001 0 0 0 39 3 L 27 3 z M 27.414062 5 L 36.585938 5 L 12 29.585938 L 7.4140625 25 L 27.414062 5 z M 28 22 A 1.0001 1.0001 0 0 0 27.292969 22.292969 L 15.292969 34.292969 A 1.0001 1.0001 0 0 0 15.292969 35.707031 L 21.292969 41.707031 L 27.292969 47.707031 A 1.0001 1.0001 0 0 0 28 48 L 40 48 A 1.0001 1.0001 0 0 0 40.707031 46.292969 L 29.414062 35 L 40.707031 23.707031 A 1.0001 1.0001 0 0 0 40 22 L 28 22 z M 28.414062 24 L 37.585938 24 L 22 39.585938 L 17.414062 35 L 28.414062 24 z M 28 36.414062 L 37.585938 46 L 28.414062 46 L 23.414062 41 L 28 36.414062 z"></path></svg>
        </div>
        <p class="card-text">Flutter</p>
      </div>
    </a>
    <a href="https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDGWZWG88ZMC5YAZY9G" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-brands fa-node-js"></em>
        </div>
        <p class="card-text">Node</p>
      </div>
    </a>
    <a href="https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_ABTESTING" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <svg xmlns="http://www.w3.org/2000/svg" viewbox="0 0 129.17021 129.38348" width="48" height="48" style="width: 48px; height: 48px; display: block; margin: 0 auto;">
            <path fill="currentColor" fill-rule="evenodd" d="M 27.970238,0 H 101.199972 A 27.970238,27.970238 0 0 1 129.17021,27.970238 V 101.413242 A 27.970238,27.970238 0 0 1 101.199972,129.38348 H 27.970238 A 27.970238,27.970238 0 0 1 0,101.413242 V 27.970238 A 27.970238,27.970238 0 0 1 27.970238,0 Z M 31.65583,29.59777 h 5.66207 v 11.60196 h 12.62432 v -11.60196 h 5.66207 v 29.04547 h -5.66207 v -12.25103 h -12.62432 v 12.25103 h -5.66207 z M 70.87079,29.59777 h 5.57819 l 9.18513,15.37462 h 0.33553 l 9.18514,-15.37462 h 5.62013 v 29.04547 h -5.62013 v -14.31991 l 0.33553,-4.86795 h -0.33553 l -7.63331,13.02178 h -3.39724 l -7.67525,-13.02178 h -0.33553 l 0.33553,4.86795 v 14.31991 h -5.57819 z M 86.24355,100.37847 q -1.97246,0 -3.77339,-0.52736 -1.80094,-0.52736 -3.30171,-1.58209 -1.50077,-1.05472 -2.61565,-2.55567 -1.11485,-1.54152 -1.75804,-3.56984 l 5.44566,-2.02831 q 0.60032,2.19058 2.1011,3.65097 1.50077,1.41982 3.94489,1.41982 0.90047,0 1.71518,-0.20284 0.85759,-0.24339 1.50077,-0.64906 0.68608,-0.44623 1.072,-1.09529 0.3859,-0.64906 0.3859,-1.50095 0,-0.81133 -0.30015,-1.46039 -0.30015,-0.64906 -1.02911,-1.21699 -0.68606,-0.56792 -1.84381,-1.09529 -1.11485,-0.52736 -2.78716,-1.09529 l -1.88667,-0.64906 q -1.24352,-0.40566 -2.5299,-1.09529 -1.24349,-0.68962 -2.2726,-1.66321 -1.0291,-0.9736 -1.71517,-2.27172 -0.6432,-1.33869 -0.6432,-3.0019 0,-1.70379 0.68608,-3.16418 0.72894,-1.50095 2.01532,-2.59624 1.32928,-1.13585 3.13019,-1.74435 1.84382,-0.64906 4.07354,-0.64906 2.31549,0 3.98778,0.60849 1.71518,0.56793 2.87292,1.50096 1.20062,0.89246 1.92957,1.98775 0.72895,1.09529 1.07198,2.06888 l -5.10264,2.02831 q -0.42879,-1.21699 -1.58653,-2.19058 -1.11487,-0.97359 -3.08732,-0.97359 -1.8867,0 -3.13019,0.85189 -1.2435,0.81133 -1.2435,2.15002 0,1.29812 1.20063,2.23114 1.20062,0.89246 3.81627,1.74435 l 1.92956,0.6085 q 1.84381,0.60849 3.34459,1.41982 1.54365,0.77076 2.61564,1.86605 1.11486,1.09529 1.67228,2.51511 0.60032,1.37925 0.60032,3.20474 0,2.27171 -0.98622,3.93493 -0.94335,1.62265 -2.44413,2.67737 -1.50078,1.05473 -3.38746,1.58209 -1.88671,0.52736 -3.68762,0.52736 z M 43.64597,100.37847 q -3.16459,0 -5.89404,-1.17642 -2.68989,-1.17642 -4.66775,-3.20474 -1.97788,-2.06888 -3.12503,-4.82739 -1.10761,-2.79907 -1.10761,-5.96324 0,-3.16418 1.10761,-5.92268 1.14715,-2.79908 3.12503,-4.82739 1.97786,-2.06888 4.66775,-3.24531 2.72945,-1.17642 5.89404,-1.17642 3.16457,0 5.85447,1.17642 2.72946,1.17643 4.70732,3.24531 1.97787,2.02831 3.08547,4.82739 1.14716,2.7585 1.14716,5.92268 0,3.16417 -1.14716,5.96324 -1.1076,2.75851 -3.08547,4.82739 -1.97786,2.02832 -4.70732,3.20474 -2.6899,1.17642 -5.85447,1.17642 z m 0,-5.19248 q 1.97786,0 3.67883,-0.7302 1.74051,-0.73019 3.00634,-2.02831 1.3054,-1.29812 2.01743,-3.12361 0.75158,-1.86605 0.75158,-4.09719 0,-2.23115 -0.75158,-4.05663 -0.71203,-1.86605 -2.01743,-3.16418 -1.26583,-1.29812 -3.00634,-2.02831 -1.70097,-0.73019 -3.67883,-0.73019 -1.97787,0 -3.71839,0.73019 -1.70096,0.73019 -3.00635,2.02831 -1.26583,1.29813 -2.01742,3.16418 -0.71204,1.82548 -0.71204,4.05663 0,2.23114 0.71204,4.09719 0.75159,1.82549 2.01742,3.12361 1.30539,1.29812 3.00635,2.02831 1.74052,0.7302 3.71839,0.7302 z M 32.86755,103.12624 h 21.247927 v 4.9444861 h -21.247927 z"></path></svg>
        </div>
        <p class="card-text">HarmonyOS</p>
      </div>
    </a>
    <a href="https://support.countly.com/hc/en-us/articles/360037813891#h_01HE7H1PHM3HJ82YDSYJWQZKNH" class="card-link" target="_blank" rel="noopener noreferrer">
      <div class="card">
        <div class="card-icon">
          <em class="fa-brands fa-java"></em>
        </div>
        <p class="card-text">Java</p>
      </div>
    </a>
  </div>