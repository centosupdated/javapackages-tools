%global         __os_install_post %{nil}

Name:           javapackages-tools
Version:        0.201902
Release:        0.boot.2%{?dist}
Summary:        DO NOT USE

AutoReqProv:    0
BuildArch:      noarch

License:        UNSPECIFIED
URL:            https://redhat.com/
Source0:        aopalliance-1.0-19.mbi.20191105.1638.git.1359628.noarch.rpm
Source1:        apache-commons-beanutils-1.9.4-2.mbi.20191105.1638.git.26f0e53.noarch.rpm
Source2:        apache-commons-collections-3.2.2-13.mbi.20191105.1638.git.674a125.noarch.rpm
Source3:        apache-commons-collections-testframework-3.2.2-13.mbi.20191105.1638.git.674a125.noarch.rpm
Source4:        apache-commons-codec-1.13-2.mbi.20191105.1638.git.e2fb8b7.noarch.rpm
Source5:        apache-commons-cli-1.4-6.mbi.20191105.1638.git.fa0d78c.noarch.rpm
Source6:        antlr-manual-2.7.7-58.mbi.20191105.1638.git.7aa674e.noarch.rpm
Source8:        antlr-tool-2.7.7-58.mbi.20191105.1638.git.7aa674e.noarch.rpm
Source9:        apache-commons-exec-1.3-10.mbi.20191105.1638.git.cb97d17.noarch.rpm
Source10:        apache-commons-compress-1.19-2.mbi.20191105.1638.git.d2b9a6c.noarch.rpm
Source11:        apache-commons-io-2.6-5.mbi.20191105.1638.git.9317d85.noarch.rpm
Source12:        apache-commons-lang3-3.9-3.mbi.20191105.1639.git.0bd4038.noarch.rpm
Source13:        apache-commons-jxpath-1.3-31.mbi.20191105.1639.git.4438b3d.noarch.rpm
Source14:        apache-commons-net-3.6-5.mbi.20191105.1639.git.2e04c28.noarch.rpm
Source15:        apache-commons-logging-1.2-15.mbi.20191105.1639.git.c6e4fa7.noarch.rpm
Source16:        apache-commons-parent-49-2.mbi.20191105.1639.git.c121c49.noarch.rpm
Source17:        apache-ivy-2.5.0~rc1-2.mbi.20191105.1639.git.8c8e6f8.noarch.rpm
Source18:        apache-parent-21-3.mbi.20191105.1642.git.c38fb68.noarch.rpm
Source19:        apiguardian-1.1.0-2.mbi.20191105.1643.git.758ef21.noarch.rpm
Source20:        apache-resource-bundles-2-22.mbi.20191105.1643.git.5d93053.noarch.rpm
Source21:        atinject-1-30.20100611svn86.mbi.20191105.1644.git.7f42990.noarch.rpm
Source22:        atinject-tck-1-30.20100611svn86.mbi.20191105.1644.git.7f42990.noarch.rpm
Source23:        aqute-bndlib-4.3.0-2.mbi.20191105.1643.git.4ceb7fb.noarch.rpm
Source24:        bnd-maven-plugin-4.3.0-2.mbi.20191105.1643.git.4ceb7fb.noarch.rpm
Source25:        aqute-bnd-4.3.0-2.mbi.20191105.1643.git.4ceb7fb.noarch.rpm
Source26:        bcel-6.4.1-2.mbi.20191105.1644.git.07a57a9.noarch.rpm
Source27:        beust-jcommander-1.78-2.mbi.20191105.1644.git.c52486e.noarch.rpm
Source28:        bsf-2.4.0-32.mbi.20191105.1644.git.14b96dd.noarch.rpm
Source30:        bsh-2.0~b6-3.mbi.20191105.1645.git.b1ff550.noarch.rpm
Source31:        bsh-manual-2.0~b6-3.mbi.20191105.1645.git.b1ff550.noarch.rpm
Source32:        cdi-api-2.0.1-2.mbi.20191105.1646.git.4f61245.noarch.rpm
Source33:        cglib-3.3.0-2.mbi.20191105.1646.git.d742c6c.noarch.rpm
Source34:        exec-maven-plugin-1.6.0-5.mbi.20191105.1646.git.9e6a26d.noarch.rpm
Source35:        easymock-4.0.2-2.mbi.20191105.1646.git.69199fe.noarch.rpm
Source36:        felix-parent-6-2.mbi.20191105.1647.git.c96b6ff.noarch.rpm
Source37:        felix-utils-1.11.2-2.mbi.20191105.1648.git.f558821.noarch.rpm
Source38:        forge-parent-38-13.mbi.20191105.1648.git.9c5652c.noarch.rpm
Source39:        fusesource-pom-1.12-2.mbi.20191105.1648.git.40af3c2.noarch.rpm
Source40:        geronimo-annotation-1.0-25.mbi.20191105.1649.git.0c10115.noarch.rpm
Source41:        geronimo-jms-1.1.1-27.mbi.20191105.1649.git.0d1b15b.noarch.rpm
Source42:        geronimo-parent-poms-1.6-27.mbi.20191105.1650.git.ecf1d47.noarch.rpm
Source43:        glassfish-legal-1.1-13.mbi.20191105.1650.git.09478f5.noarch.rpm
Source44:        glassfish-annotation-api-1.2-15.mbi.20191105.1650.git.956e3e7.noarch.rpm
Source45:        glassfish-servlet-api-4.0.1-2.mbi.20191105.1650.git.2207bad.noarch.rpm
Source46:        glassfish-master-pom-8-13.mbi.20191105.1651.git.59228df.noarch.rpm
Source47:        guice-assistedinject-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source48:        guice-parent-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source49:        guice-jndi-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source50:        guice-extensions-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source51:        guice-multibindings-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source52:        guice-servlet-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source53:        guice-throwingproviders-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source54:        guice-grapher-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source55:        guice-bom-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source56:        guice-jmx-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source57:        google-guice-4.2.2-3.mbi.20191105.1651.git.54302a1.noarch.rpm
Source58:        hamcrest-2.2-2.mbi.20191105.1651.git.51c46d1.noarch.rpm
Source59:        httpcomponents-client-4.5.10-2.mbi.20191105.1651.git.48ebbe0.noarch.rpm
Source60:        guava-28.1-2.mbi.20191105.1651.git.ca85071.noarch.rpm
Source61:        guava-testlib-28.1-2.mbi.20191105.1651.git.ca85071.noarch.rpm
Source62:        isorelax-0-0.25.release20050331.mbi.20191105.1652.git.c62c63f.noarch.rpm
Source63:        httpcomponents-core-4.4.12-2.mbi.20191105.1652.git.8bdac8f.noarch.rpm
Source64:        httpcomponents-project-11-2.mbi.20191105.1652.git.21431a6.noarch.rpm
Source65:        jakarta-oro-2.0.8-25.mbi.20191105.1652.git.59de9a9.noarch.rpm
Source66:        jansi-1.18-3.mbi.20191105.1654.git.1b5987f.noarch.rpm
Source67:        java_cup-0.11b-10.mbi.20191105.1654.git.e2f04fb.noarch.rpm
Source68:        java_cup-manual-0.11b-10.mbi.20191105.1654.git.e2f04fb.noarch.rpm
Source69:        javacc-maven-plugin-2.6-27.mbi.20191105.1654.git.584b6a3.noarch.rpm
Source70:        javamail-1.6.2-2.mbi.20191105.1654.git.0e31023.noarch.rpm
Source71:        javapackages-config-maven-3.6-5.3.1-6.mbi.20191105.1655.git.27c16c2.noarch.rpm
Source72:        javapackages-filesystem-5.3.1-6.mbi.20191105.1655.git.27c16c2.noarch.rpm
Source73:        javapackages-tools-5.3.1-6.mbi.20191105.1655.git.27c16c2.noarch.rpm
Source74:        javapackages-local-5.3.1-6.mbi.20191105.1655.git.27c16c2.noarch.rpm
Source75:        ivy-local-5.3.1-6.mbi.20191105.1655.git.27c16c2.noarch.rpm
Source76:        maven-local-5.3.1-6.mbi.20191105.1655.git.27c16c2.noarch.rpm
Source77:        jboss-parent-20-6.mbi.20191105.1655.git.9d3ae08.noarch.rpm
Source78:        jaxen-demo-1.2.0-2.mbi.20191105.1655.git.d775466.noarch.rpm
Source79:        jaxen-1.2.0-2.mbi.20191105.1655.git.d775466.noarch.rpm
Source80:        jboss-interceptors-1.2-api-1.0.0-11.mbi.20191105.1656.git.8faf99f.noarch.rpm
Source81:        jdepend-2.9.1-20.mbi.20191105.1656.git.ab16eb6.noarch.rpm
Source82:        jdepend-demo-2.9.1-20.mbi.20191105.1656.git.ab16eb6.noarch.rpm
Source83:        jdependency-1.2-4.mbi.20191105.1658.git.bfcd3a8.noarch.rpm
Source84:        jdom-demo-1.1.3-19.mbi.20191105.1658.git.7b444ea.noarch.rpm
Source85:        jdom-1.1.3-19.mbi.20191105.1658.git.7b444ea.noarch.rpm
Source86:        jdom2-2.0.6-14.mbi.20191105.1658.git.13d138c.noarch.rpm
Source87:        jflex-1.7.0-2.mbi.20191105.1658.git.0f7ff11.noarch.rpm
Source88:        jsoup-1.12.1-2.mbi.20191105.1659.git.d7def71.noarch.rpm
Source89:        jsch-0.1.55-3.mbi.20191105.1659.git.74ebf19.noarch.rpm
Source90:        jsr-305-0-0.24.20130910svn.mbi.20191105.1659.git.70095c8.noarch.rpm
Source91:        jtidy-1.0-0.32.20101207svn1261.mbi.20191105.1659.git.25d139b.noarch.rpm
Source92:        junit-4.12-11.mbi.20191105.1659.git.d0f7b6e.noarch.rpm
Source93:        junit-manual-4.12-11.mbi.20191105.1659.git.d0f7b6e.noarch.rpm
Source94:        junit5-5.5.2-3.mbi.20191105.1659.git.ca54c4e.noarch.rpm
Source95:        jzlib-1.1.3-10.mbi.20191105.1700.git.af37656.noarch.rpm
Source96:        jzlib-demo-1.1.3-10.mbi.20191105.1700.git.af37656.noarch.rpm
Source97:        jvnet-parent-5-2.mbi.20191105.1700.git.69ecfdf.noarch.rpm
Source98:        log4j12-1.2.17-24.mbi.20191105.1700.git.322654f.noarch.rpm
Source99:        maven-antrun-plugin-1.8-8.mbi.20191105.1702.git.3278880.noarch.rpm
Source100:        maven-artifact-resolver-1.0-20.mbi.20191105.1703.git.d697e81.noarch.rpm
Source101:        maven-compiler-plugin-3.8.1-2.mbi.20191105.1703.git.95cc31f.noarch.rpm
Source102:        maven-dependency-analyzer-1.11.1-2.mbi.20191105.1703.git.9e0fca5.noarch.rpm
Source103:        maven-clean-plugin-3.1.0-4.mbi.20191105.1703.git.94e843a.noarch.rpm
Source104:        maven-common-artifact-filters-3.1.0-2.mbi.20191105.1703.git.f0c0e52.noarch.rpm
Source105:        maven-dependency-plugin-3.1.1-2.mbi.20191105.1704.git.e6b3a71.noarch.rpm
Source106:        maven-dependency-tree-3.0.1-3.mbi.20191105.1704.git.df885ca.noarch.rpm
Source107:        maven-file-management-3.0.0-7.mbi.20191105.1706.git.fc42ff5.noarch.rpm
Source108:        maven-doxia-sitetools-1.9.1-2.mbi.20191105.1706.git.9ed7e44.noarch.rpm
Source109:        maven-enforcer-plugin-3.0.0~M2-2.mbi.20191105.1706.git.535295d.noarch.rpm
Source110:        maven-enforcer-3.0.0~M2-2.mbi.20191105.1706.git.535295d.noarch.rpm
Source111:        maven-enforcer-rules-3.0.0~M2-2.mbi.20191105.1706.git.535295d.noarch.rpm
Source112:        maven-enforcer-api-3.0.0~M2-2.mbi.20191105.1706.git.535295d.noarch.rpm
Source113:        maven-invoker-3.0.1-2.mbi.20191105.1707.git.298f3d1.noarch.rpm
Source114:        maven-filtering-3.1.1-7.mbi.20191105.1707.git.2688ba1.noarch.rpm
Source115:        maven-invoker-plugin-3.2.1-2.mbi.20191105.1707.git.29846b2.noarch.rpm
Source116:        maven-plugin-build-helper-1.9.1-10.mbi.20191105.1707.git.ac62f3e.noarch.rpm
Source117:        maven-mapping-3.0.0-9.mbi.20191105.1707.git.554a74f.noarch.rpm
Source118:        maven-plugin-bundle-4.2.1-2.mbi.20191105.1707.git.be90356.noarch.rpm
Source119:        maven-parent-33-3.mbi.20191105.1708.git.0da9f41.noarch.rpm
Source120:        maven-plugin-tools-generators-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source121:        maven-plugin-annotations-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source122:        maven-plugin-tools-api-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source123:        maven-plugin-tools-javadocs-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source124:        maven-script-beanshell-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source125:        maven-plugin-tools-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source126:        maven-plugin-tools-java-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source127:        maven-script-ant-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source128:        maven-plugin-tools-model-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source129:        maven-plugin-tools-beanshell-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source130:        maven-plugin-tools-ant-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source131:        maven-script-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source132:        maven-plugin-plugin-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source133:        maven-plugin-tools-annotations-3.6.0-3.mbi.20191105.1708.git.8dd1e50.noarch.rpm
Source134:        maven-plugin-testing-tools-3.3.0-14.mbi.20191105.1708.git.7459d68.noarch.rpm
Source135:        maven-test-tools-3.3.0-14.mbi.20191105.1708.git.7459d68.noarch.rpm
Source136:        maven-plugin-testing-harness-3.3.0-14.mbi.20191105.1708.git.7459d68.noarch.rpm
Source137:        maven-plugin-testing-3.3.0-14.mbi.20191105.1708.git.7459d68.noarch.rpm
Source138:        maven-remote-resources-plugin-1.6.0-2.mbi.20191105.1723.git.ed49ffa.noarch.rpm
Source139:        maven-reporting-api-3.0-16.mbi.20191105.1724.git.a75053d.noarch.rpm
Source140:        maven-reporting-impl-3.0.0-6.mbi.20191105.1724.git.fb6991c.noarch.rpm
Source141:        maven-resources-plugin-3.1.0-5.mbi.20191105.1725.git.bfae53f.noarch.rpm
Source142:        maven-script-interpreter-1.2-3.mbi.20191105.1726.git.1454e6e.noarch.rpm
Source143:        maven-shade-plugin-3.2.1-2.mbi.20191105.1726.git.3e4b9e3.noarch.rpm
Source144:        maven-shared-incremental-1.1-16.mbi.20191105.1726.git.2350b53.noarch.rpm
Source145:        maven-shared-io-3.0.0-7.mbi.20191105.1727.git.39ec72e.noarch.rpm
Source146:        maven-shared-utils-3.2.1-0.3.mbi.20191105.1727.git.d32376c.noarch.rpm
Source147:        maven-failsafe-plugin-3.0.0~M3-4.mbi.20191105.1728.git.c359166.noarch.rpm
Source148:        maven-surefire-provider-testng-3.0.0~M3-4.mbi.20191105.1728.git.c359166.noarch.rpm
Source149:        maven-surefire-3.0.0~M3-4.mbi.20191105.1728.git.c359166.noarch.rpm
Source150:        maven-surefire-plugin-3.0.0~M3-4.mbi.20191105.1728.git.c359166.noarch.rpm
Source151:        maven-surefire-provider-junit5-3.0.0~M3-4.mbi.20191105.1728.git.c359166.noarch.rpm
Source152:        maven-surefire-provider-junit-3.0.0~M3-4.mbi.20191105.1728.git.c359166.noarch.rpm
Source153:        maven-verifier-1.6-8.mbi.20191105.1728.git.e96e1e8.noarch.rpm
Source154:        mockito-3.1.2-2.mbi.20191105.1728.git.5d34ecb.noarch.rpm
Source155:        maven-settings-2.2.1-64.mbi.20191105.1728.git.4c3f570.noarch.rpm
Source156:        maven-artifact-manager-2.2.1-64.mbi.20191105.1728.git.4c3f570.noarch.rpm
Source157:        maven-artifact-2.2.1-64.mbi.20191105.1728.git.4c3f570.noarch.rpm
Source158:        maven-project-2.2.1-64.mbi.20191105.1728.git.4c3f570.noarch.rpm
Source159:        maven-profile-2.2.1-64.mbi.20191105.1728.git.4c3f570.noarch.rpm
Source160:        maven-model-2.2.1-64.mbi.20191105.1728.git.4c3f570.noarch.rpm
Source161:        maven-toolchain-2.2.1-64.mbi.20191105.1728.git.4c3f570.noarch.rpm
Source162:        maven-monitor-2.2.1-64.mbi.20191105.1728.git.4c3f570.noarch.rpm
Source163:        maven-plugin-descriptor-2.2.1-64.mbi.20191105.1728.git.4c3f570.noarch.rpm
Source164:        maven-plugin-registry-2.2.1-64.mbi.20191105.1728.git.4c3f570.noarch.rpm
Source165:        modello-1.11-2.mbi.20191105.1729.git.02fb9c0.noarch.rpm
Source166:        munge-maven-plugin-1.0-13.mbi.20191105.1729.git.0eb818a.noarch.rpm
Source167:        mojo-parent-40-8.mbi.20191105.1729.git.fd29537.noarch.rpm
Source168:        objectweb-asm-7.2-2.mbi.20191105.1729.git.9eb75fb.noarch.rpm
Source169:        objectweb-pom-1.5-9.mbi.20191105.1730.git.235ac87.noarch.rpm
Source170:        objenesis-3.1-2.mbi.20191105.1730.git.17beaa4.noarch.rpm
Source171:        opentest4j-1.2.0-2.mbi.20191105.1730.git.e46fc2e.noarch.rpm
Source172:        osgi-compendium-7.0.0-4.mbi.20191105.1732.git.4aa8936.noarch.rpm
Source173:        osgi-annotation-7.0.0-3.mbi.20191105.1732.git.499f1f8.noarch.rpm
Source174:        osgi-core-7.0.0-4.mbi.20191105.1732.git.186050f.noarch.rpm
Source175:        plexus-ant-factory-1.0~alpha.2.1-2.mbi.20191105.1733.git.a2017dd.noarch.rpm
Source176:        plexus-bsh-factory-1.0~alpha.7-2.mbi.20191105.1733.git.25acb9f.noarch.rpm
Source177:        plexus-build-api-0.0.7-22.mbi.20191105.1733.git.e03daa0.noarch.rpm
Source178:        plexus-classworlds-2.6.0-3.mbi.20191105.1734.git.3658c50.noarch.rpm
Source179:        plexus-compiler-extras-2.8.5-3.mbi.20191105.1734.git.2388113.noarch.rpm
Source180:        plexus-compiler-pom-2.8.5-3.mbi.20191105.1734.git.2388113.noarch.rpm
Source181:        plexus-compiler-2.8.5-3.mbi.20191105.1734.git.2388113.noarch.rpm
Source182:        plexus-component-api-1.0~alpha.15-2.mbi.20191105.1734.git.1ef76d6.noarch.rpm
Source183:        plexus-component-factories-pom-1.0~alpha.11-2.mbi.20191105.1734.git.f792432.noarch.rpm
Source184:        plexus-components-pom-4.0-2.mbi.20191105.1736.git.c2be4f9.noarch.rpm
Source185:        plexus-i18n-1.0~beta.10-2.mbi.20191105.1737.git.dccd6ea.noarch.rpm
Source186:        plexus-interpolation-1.26-2.mbi.20191105.1737.git.f1e9baa.noarch.rpm
Source187:        plexus-io-3.2.0-2.mbi.20191105.1737.git.ac28e9c.noarch.rpm
Source188:        plexus-languages-0.9.10-5.mbi.20191105.1737.git.5e87be4.noarch.rpm
Source189:        plexus-velocity-1.2-6.mbi.20191105.1737.git.32f2b7f.noarch.rpm
Source190:        plexus-resources-1.1.0-2.mbi.20191105.1737.git.d2f6106.noarch.rpm
Source191:        plexus-sec-dispatcher-1.4-28.mbi.20191105.1737.git.d19d527.noarch.rpm
Source192:        plexus-pom-5.1-2.mbi.20191105.1737.git.d44cf21.noarch.rpm
Source193:        plexus-utils-3.3.0-2.mbi.20191105.1737.git.38a5ef1.noarch.rpm
Source194:        regexp-1.5-28.mbi.20191105.1737.git.6be9f67.noarch.rpm
Source195:        slf4j-jdk14-1.7.28-2.mbi.20191105.1738.git.96388bb.noarch.rpm
Source196:        jcl-over-slf4j-1.7.28-2.mbi.20191105.1738.git.96388bb.noarch.rpm
Source197:        slf4j-log4j12-1.7.28-2.mbi.20191105.1738.git.96388bb.noarch.rpm
Source198:        slf4j-manual-1.7.28-2.mbi.20191105.1738.git.96388bb.noarch.rpm
Source199:        jul-to-slf4j-1.7.28-2.mbi.20191105.1738.git.96388bb.noarch.rpm
Source200:        slf4j-sources-1.7.28-2.mbi.20191105.1738.git.96388bb.noarch.rpm
Source201:        slf4j-1.7.28-2.mbi.20191105.1738.git.96388bb.noarch.rpm
Source202:        log4j-over-slf4j-1.7.28-2.mbi.20191105.1738.git.96388bb.noarch.rpm
Source203:        slf4j-jcl-1.7.28-2.mbi.20191105.1738.git.96388bb.noarch.rpm
Source204:        sonatype-oss-parent-7-16.mbi.20191105.1739.git.9ec81e7.noarch.rpm
Source205:        sonatype-plugins-parent-8-14.mbi.20191105.1740.git.a2c27b0.noarch.rpm
Source206:        spec-version-maven-plugin-1.2-13.mbi.20191105.1741.git.7d7a7bd.noarch.rpm
Source207:        spice-parent-26-10.mbi.20191105.1741.git.d8ab0e0.noarch.rpm
Source208:        univocity-parsers-2.8.3-2.mbi.20191105.1741.git.6cc5466.noarch.rpm
Source209:        testng-7.0.0-2.mbi.20191105.1741.git.979ced6.noarch.rpm
Source210:        weld-parent-39-2.mbi.20191105.1741.git.cfd940f.noarch.rpm
Source211:        xerces-j2-demo-2.12.0-4.mbi.20191105.1741.git.67d57f8.noarch.rpm
Source212:        xerces-j2-2.12.0-4.mbi.20191105.1741.git.67d57f8.noarch.rpm
Source213:        xbean-4.14-3.mbi.20191105.1741.git.e5c1de6.noarch.rpm
Source214:        xml-commons-apis-1.4.01-27.mbi.20191105.1742.git.5a0d310.noarch.rpm
Source215:        xml-commons-apis-manual-1.4.01-27.mbi.20191105.1742.git.5a0d310.noarch.rpm
Source216:        xalan-j2-xsltc-2.7.2-2.mbi.20191105.1741.git.cdb7c0f.noarch.rpm
Source217:        xalan-j2-manual-2.7.2-2.mbi.20191105.1741.git.cdb7c0f.noarch.rpm
Source218:        xalan-j2-2.7.2-2.mbi.20191105.1741.git.cdb7c0f.noarch.rpm
Source219:        velocity-manual-1.7-26.mbi.20191105.1741.git.d7016da.noarch.rpm
Source220:        velocity-demo-1.7-26.mbi.20191105.1741.git.d7016da.noarch.rpm
Source221:        velocity-1.7-26.mbi.20191105.1741.git.d7016da.noarch.rpm
Source222:        xml-commons-resolver-1.2-28.mbi.20191105.1742.git.5ae1f46.noarch.rpm
Source223:        xmlunit-placeholders-2.6.3-2.mbi.20191105.1742.git.52471fc.noarch.rpm
Source224:        xmlunit-assertj-2.6.3-2.mbi.20191105.1742.git.52471fc.noarch.rpm
Source225:        xmlunit-2.6.3-2.mbi.20191105.1742.git.52471fc.noarch.rpm
Source226:        xmlunit-matchers-2.6.3-2.mbi.20191105.1742.git.52471fc.noarch.rpm
Source227:        xmlunit-legacy-2.6.3-2.mbi.20191105.1742.git.52471fc.noarch.rpm
Source228:        xmlunit-core-2.6.3-2.mbi.20191105.1742.git.52471fc.noarch.rpm
Source229:        xz-java-1.8-4.mbi.20191105.1742.git.246e918.noarch.rpm
Source230:        maven-artifact-transfer-0.11.0-1.mbi.20191105.1825.git.cbdd922.noarch.rpm
Source231:        javacc-7.0.4-5.mbi.20191106.1646.git.e2e0c09.noarch.rpm
Source232:        javacc-demo-7.0.4-5.mbi.20191106.1646.git.e2e0c09.noarch.rpm
Source233:        sisu-0.3.4-1.mbi.20191106.1723.git.a9ccd00.noarch.rpm
Source234:        sisu-mojos-0.3.4-1.mbi.20191106.1725.git.1c71d2b.noarch.rpm
Source235:        maven-3.6.2-2.mbi.20191106.1729.git.9f25715.noarch.rpm
Source236:        maven-lib-3.6.2-2.mbi.20191106.1729.git.9f25715.noarch.rpm
Source237:        maven-resolver-1.4.1-2.mbi.20191106.1729.git.b684915.noarch.rpm
Source238:        plexus-cipher-1.7-16.mbi.20191106.1729.git.45dd6de.noarch.rpm
Source239:        maven-doxia-module-xhtml-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source240:        maven-doxia-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source241:        maven-doxia-sink-api-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source242:        maven-doxia-module-rtf-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source243:        maven-doxia-module-twiki-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source244:        maven-doxia-module-latex-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source245:        maven-doxia-core-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source246:        maven-doxia-module-xdoc-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source247:        maven-doxia-module-apt-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source248:        maven-doxia-module-xhtml5-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source249:        maven-doxia-module-docbook-simple-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source250:        maven-doxia-modules-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source251:        maven-doxia-test-docs-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source252:        maven-doxia-module-fml-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source253:        maven-doxia-logging-api-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source254:        maven-doxia-module-confluence-1.9-2.mbi.20191107.1335.git.6d7623a.noarch.rpm
Source255:        qdox-2.0~M10-2.mbi.20191107.1400.git.d82dca5.noarch.rpm
Source256:        ant-javamail-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source257:        ant-testutil-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source258:        ant-apache-resolver-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source259:        ant-junit-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source260:        ant-commons-net-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source261:        ant-apache-bsf-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source262:        ant-apache-regexp-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source263:        ant-junit5-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source264:        ant-jdepend-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source265:        ant-jmf-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source266:        ant-antlr-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source267:        ant-commons-logging-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source268:        ant-apache-xalan2-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source269:        ant-apache-log4j-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source270:        ant-apache-bcel-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source271:        ant-manual-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source272:        ant-xz-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source273:        ant-swing-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source274:        ant-imageio-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source275:        ant-apache-oro-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source276:        ant-lib-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source277:        ant-jsch-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source278:        ant-1.10.7-2.mbi.20191108.1419.git.5832a44.noarch.rpm
Source279:        xmvn-connector-aether-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source280:        xmvn-api-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source281:        xmvn-tools-pom-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source282:        xmvn-connector-ivy-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source283:        xmvn-core-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source284:        xmvn-mojo-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source285:        xmvn-resolve-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source286:        xmvn-bisect-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source287:        xmvn-minimal-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source288:        xmvn-parent-pom-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source289:        xmvn-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source290:        xmvn-subst-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source291:        xmvn-install-4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142.noarch.rpm
Source292:        plexus-archiver-4.2.1-1.mbi.20191120.1044.git.dc50996.noarch.rpm
Source293:        maven-archiver-3.5.0-1.mbi.20191120.1050.git.b393f41.noarch.rpm
Source294:        plexus-containers-component-metadata-2.1.0-1.mbi.20191120.1104.git.38f9b8e.noarch.rpm
Source295:        plexus-containers-component-annotations-2.1.0-1.mbi.20191120.1104.git.38f9b8e.noarch.rpm
Source296:        plexus-containers-2.1.0-1.mbi.20191120.1104.git.38f9b8e.noarch.rpm
Source297:        plexus-containers-container-default-2.1.0-1.mbi.20191120.1104.git.38f9b8e.noarch.rpm
Source298:        assertj-core-3.14.0-1.mbi.20191120.1506.git.2669100.noarch.rpm
Source299:        maven-assembly-plugin-3.2.0-1.mbi.20191120.1509.git.5e9cb32.noarch.rpm
Source300:        maven-jar-plugin-3.2.0-1.mbi.20191120.1535.git.f7d146e.noarch.rpm
Source301:        maven-source-plugin-3.2.0-1.mbi.20191120.1615.git.364aa7c.noarch.rpm
Source302:        maven-wagon-3.3.4-1.mbi.20191121.0749.git.5d8baf5.noarch.rpm
Source303:        byte-buddy-agent-1.10.3-1.mbi.20191121.1621.git.b106f94.noarch.rpm
Source304:        byte-buddy-maven-plugin-1.10.3-1.mbi.20191121.1621.git.b106f94.noarch.rpm
Source305:        byte-buddy-parent-1.10.3-1.mbi.20191121.1621.git.b106f94.noarch.rpm
Source306:        byte-buddy-1.10.3-1.mbi.20191121.1621.git.b106f94.noarch.rpm

Requires:       maven-lib >= 3.4.0
Requires:       mvn(cglib:cglib)
Requires:       mvn(org.apache.xbean:xbean-reflect)
Requires:       mvn(org.apache.maven.reporting:maven-reporting-api)
Requires:       mvn(org.apache.maven.doxia:doxia-module-xdoc)
Requires:       mvn(org.codehaus.plexus:plexus-compiler-javac)
Requires:       mvn(org.xmlunit:xmlunit-core) = 2.6.3
Requires:       mvn(org.apache.maven.shared:maven-mapping)
Requires:       mvn(org.apache.maven:maven-plugin-registry) = 2.2.1
Requires:       config(ant-apache-oro) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.fedoraproject.xmvn:xmvn-core) = 4.0.0.SNAPSHOT
Requires:       mvn(org.apache.maven.doxia:doxia-decoration-model)
Requires:       findutils
Requires:       config(ant-apache-log4j) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-api) = 3.6.0
Requires:       mvn(java_cup:java_cup)
Requires:       mvn(org.apache.maven.doxia:doxia-module-apt)
Requires:       mvn(org.apache.maven:maven-archiver)
Requires:       mvn(org.apache.maven.plugins:maven-antrun-plugin)
Requires:       maven-lib
Requires:       mvn(org.apache.maven.plugins:maven-surefire-plugin)
Requires:       mvn(org.apache.maven.plugins:maven-resources-plugin)
Requires:       javapackages-filesystem
Requires:       mvn(log4j:log4j:1.2.17)
Requires:       ant = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(biz.aQute.bnd:biz.aQute.bndlib)
Requires:       mvn(org.apache.velocity:velocity)
Requires:       apache-ivy >= 2.3.0-8
Requires:       mvn(org.osgi:osgi.core)
Requires:       /bin/sh
Requires:       mvn(org.ow2.asm:asm-util)
Requires:       osgi(slf4j.api) = 1.7.28
Requires:       junit
Requires:       mvn(org.apache.maven.doxia:doxia-module-xhtml5)
Requires:       xmvn-connector-aether = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Requires:       mvn(org.jsoup:jsoup)
Requires:       java-headless >= 1:11
Requires:       osgi(org.apache.xerces)
Requires:       config(ant-jmf) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.maven.surefire:maven-surefire-common)
Requires:       mvn(org.codehaus.plexus:plexus-utils)
Requires:       apache-commons-compress
Requires:       python3-six
Requires:       mvn(com.univocity:univocity-parsers)
Requires:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-model) = 3.6.0
Requires:       mvn(org.apache.maven:maven-artifact:2.2.1) = 2.2.1
Requires:       mvn(org.apache.maven.resolver:maven-resolver-spi)
Requires:       config(aqute-bnd) = 4.3.0-2.mbi.20191105.1643.git.4ceb7fb
Requires:       mvn(net.bytebuddy:byte-buddy)
Requires:       bcel
Requires:       mvn(org.apache.httpcomponents:httpclient)
Requires:       config(ant-apache-bcel) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.tukaani:xz)
Requires:       mvn(org.codehaus.plexus:plexus-ant-factory)
Requires:       mvn(org.ow2.asm:asm-tree)
Requires:       mvn(org.apache.ant:ant-launcher)
Requires:       mvn(org.apache.maven.surefire:maven-surefire-common) = 3.0.0.M3
Requires:       plexus-interpolation
Requires:       mvn(commons-logging:commons-logging-api)
Requires:       mvn(commons-codec:commons-codec)
Requires:       mvn(commons-collections:commons-collections)
Requires:       mvn(org.apache.maven.enforcer:enforcer-rules) = 3.0.0.M2
Requires:       mvn(org.apache.maven.enforcer:enforcer-api) = 3.0.0.M2
Requires:       (maven-surefire-provider-junit = 3.0.0~M3-4.mbi.20191105.1728.git.c359166 if junit)
Requires:       mvn(com.google.inject:guice::no_aop:)
Requires:       maven-lib = 1:3.6.2-2.mbi.20191106.1729.git.9f25715
Requires:       maven >= 3.6.1
Requires:       velocity = 1.7-26.mbi.20191105.1741.git.d7016da
Requires:       mvn(org.apache.maven.doxia:doxia-site-renderer)
Requires:       mvn(org.apache.felix:org.apache.felix.utils)
Requires:       mvn(oro:oro)
Requires:       mvn(antlr:antlr)
Requires:       config(ant-jsch) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.maven.resolver:maven-resolver-util)
Requires:       mvn(org.apache:apache:pom:)
Requires:       mvn(org.apache.maven.plugins:maven-enforcer-plugin)
Requires:       java-11-openjdk-headless
Requires:       mvn(org.apache.maven.shared:maven-shared-io)
Requires:       mvn(bsf:bsf)
Requires:       jzlib = 1.1.3-10.mbi.20191105.1700.git.af37656
Requires:       xmvn-subst
Requires:       mvn(org.apache.maven.shared:file-management)
Requires:       mvn(org.apache.httpcomponents:httpcore)
Requires:       mvn(org.codehaus.plexus:plexus-i18n)
Requires:       mvn(xml-resolver:xml-resolver)
Requires:       mvn(org.codehaus.plexus:plexus-compiler-api) = 2.8.5
Requires:       mvn(org.apache.maven.shared:maven-shared-utils)
Requires:       xmvn-connector-ivy
Requires:       mvn(org.hamcrest:hamcrest-core)
Requires:       mvn(org.sonatype.plexus:plexus-cipher)
Requires:       publicsuffix-list
Requires:       mvn(org.eclipse.aether:aether-api)
Requires:       mvn(net.bytebuddy:byte-buddy-dep) = 1.10.3
Requires:       mvn(org.sonatype.plexus:plexus-build-api)
Requires:       mvn(org.apache.maven.shared:maven-invoker)
Requires:       xmvn-connector-aether
Requires:       mvn(net.bytebuddy:byte-buddy-agent)
Requires:       mvn(com.beust:jcommander)
Requires:       maven-wagon
Requires:       guava
Requires:       mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
Requires:       config(ant-commons-net) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.maven.plugins:maven-source-plugin)
Requires:       mvn(org.ow2.asm:asm-analysis)
Requires:       jzlib >= 0:1.0.5
Requires:       mvn(org.apache.maven:maven-artifact-manager) = 2.2.1
Requires:       mvn(org.apache.maven.doxia:doxia-logging-api)
Requires:       mvn(org.sonatype.forge:forge-parent:pom:)
Requires:       mvn(javax.inject:javax.inject)
Requires:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools:pom:) = 3.6.0
Requires:       /usr/bin/bash
Requires:       mvn(org.codehaus.plexus:plexus-velocity)
Requires:       (alternatives if fedora-release >= 30 else chkconfig)
Requires:       mvn(org.slf4j:slf4j-simple)
Requires:       java-headless
Requires:       config(ant-jdepend) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(com.thoughtworks.qdox:qdox)
Requires:       mvn(commons-io:commons-io)
Requires:       mvn(org.apache.maven.plugin-tools:maven-plugin-annotations) = 3.6.0
Requires:       mvn(org.apache.maven.doxia:doxia-core) = 1.9
Requires:       mvn(org.apache.maven.shared:maven-dependency-analyzer)
Requires:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-generators) = 3.6.0
Requires:       mvn(org.assertj:assertj-core)
Requires:       mvn(junit:junit)
Requires:       mvn(org.apache.maven.plugins:maven-assembly-plugin)
Requires:       mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
Requires:       mvn(jdepend:jdepend)
Requires:       mvn(org.codehaus.plexus:plexus-container-default)
Requires:       mvn(org.apache.maven:maven-core)
Requires:       mvn(org.apache.maven.shared:maven-script-interpreter)
Requires:       regexp
Requires:       mvn(org.apache.maven.shared:maven-artifact-resolver)
Requires:       mvn(com.google.inject:guice-parent:pom:) = 4.2.2
Requires:       mvn(biz.aQute.bnd:biz.aQute.bndlib) = 4.3.0
Requires:       mvn(org.apache.maven:maven-toolchain)
Requires:       xmvn-mojo
Requires:       mvn(org.codehaus.plexus:plexus-classworlds)
Requires:       config(ant-apache-regexp) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       config(ant-apache-bsf) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       jdepend = 2.9.1-20.mbi.20191105.1656.git.ab16eb6
Requires:       mvn(net.sf.jtidy:jtidy)
Requires:       mvn(org.slf4j:slf4j-nop)
Requires:       apache-commons-lang3
Requires:       mvn(aopalliance:aopalliance)
Requires:       mvn(org.codehaus.plexus:plexus-compiler-api)
Requires:       mvn(org.apache.maven:maven-repository-metadata)
Requires:       mvn(javax.annotation:jsr250-api)
Requires:       mvn(org.apache.maven:maven-parent:pom:)
Requires:       config(ant-antlr) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.maven.resolver:maven-resolver-api)
Requires:       mvn(org.apache.maven:maven-compat)
Requires:       config(ant-swing) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(com.sun.mail:javax.mail)
Requires:       mvn(org.apache.maven:maven-model:2.2.1) = 2.2.1
Requires:       mvn(org.apache.bcel:bcel)
Requires:       atinject
Requires:       apache-commons-collections = 3.2.2-13.mbi.20191105.1638.git.674a125
Requires:       mvn(org.osgi:osgi.annotation)
Requires:       mvn(org.apache.maven.doxia:doxia-sink-api) = 1.9
Requires:       mvn(org.apache.maven.doxia:doxia-logging-api) = 1.9
Requires:       config(ant-imageio) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(classworlds:classworlds)
Requires:       mvn(org.eclipse.aether:aether-util)
Requires:       mvn(org.codehaus.plexus:plexus:pom:)
Requires:       xmvn-api = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Requires:       mvn(bsh:bsh)
Requires:       xml-commons-resolver >= 1.2
Requires:       mvn(javax.enterprise:cdi-api)
Requires:       mvn(xalan:xalan)
Requires:       mvn(org.apache.maven.wagon:wagon-provider-api)
Requires:       mvn(org.objenesis:objenesis)
Requires:       mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
Requires:       mvn(com.jcraft:jsch)
Requires:       mvn(org.slf4j:slf4j-api)
Requires:       mvn(org.codehaus.plexus:plexus-compiler-manager)
Requires:       mvn(org.ow2.asm:asm-commons)
Requires:       /usr/bin/python3
Requires:       mvn(org.apache.maven.shared:maven-filtering)
Requires:       maven-resolver
Requires:       xmvn-minimal
Requires:       config(ant-junit) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.maven:maven-settings)
Requires:       mvn(org.apache.maven.shared:maven-shared-incremental)
Requires:       javapackages-local = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Requires:       mvn(org.codehaus.plexus:plexus-components:pom:)
Requires:       mvn(org.codehaus.plexus:plexus-component-annotations)
Requires:       mvn(org.osgi:osgi.cmpn)
Requires:       javapackages-filesystem = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Requires:       google-guice
Requires:       procps-ng
Requires:       python3-lxml
Requires:       xalan-j2 >= 2.7.1
Requires:       mvn(org.apache.maven.reporting:maven-reporting-impl)
Requires:       mvn(org.vafer:jdependency)
Requires:       xmvn-minimal = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Requires:       mvn(org.apache.maven.plugins:maven-plugin-plugin)
Requires:       mvn(org.apache.maven.surefire:surefire-grouper) = 3.0.0.M3
Requires:       plexus-containers-component-annotations
Requires:       mvn(org.codehaus.plexus:plexus-container-default) = 2.1.0
Requires:       config(ant-apache-xalan2) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.maven.doxia:doxia-sink-api)
Requires:       mvn(org.codehaus.plexus:plexus-java)
Requires:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-annotations) = 3.6.0
Requires:       mvn(org.sonatype.plexus:plexus-sec-dispatcher)
Requires:       /usr/bin/sh
Requires:       xerces-j2 = 2.12.0-4.mbi.20191105.1741.git.67d57f8
Requires:       javapackages-tools = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Requires:       mvn(org.apache.maven.shared:maven-dependency-tree)
Requires:       mvn(com.google.inject:guice) = 4.2.2
Requires:       rtld(GNU_HASH)
Requires:       mvn(org.jdom:jdom2)
Requires:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-java) = 3.6.0
Requires:       config(ant-javamail) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       apache-commons-cli
Requires:       mvn(org.apache.felix:maven-bundle-plugin)
Requires:       mvn(com.google.guava:guava) = 28.1.jre
Requires:       config(javapackages-local) = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Requires:       mvn(org.apache.maven.plugins:maven-jar-plugin)
Requires:       mvn(org.apache.maven.surefire:surefire-api) = 3.0.0.M3
Requires:       mvn(org.junit.platform:junit-platform-launcher)
Requires:       mvn(net.java.dev.javacc:javacc)
Requires:       mvn(org.opentest4j:opentest4j)
Requires:       mvn(org.apache.maven:maven-plugin-api)
Requires:       mvn(org.apache.maven.resolver:maven-resolver-impl)
Requires:       (maven-surefire-provider-testng = 3.0.0~M3-4.mbi.20191105.1728.git.c359166 if testng)
Requires:       mvn(org.apache.maven.plugins:maven-compiler-plugin)
Requires:       glassfish-master-pom
Requires:       osgi(org.apache.xml.resolver)
Requires:       mvn(commons-logging:commons-logging)
Requires:       config(javapackages-tools) = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Requires:       osgi(org.junit)
Requires:       mvn(org.apache.maven:maven-settings:2.2.1) = 2.2.1
Requires:       jdom = 1.1.3-19.mbi.20191105.1658.git.7b444ea
Requires:       mvn(org.apache.maven.doxia:doxia-core)
Requires:       mvn(org.apache.maven.doxia:doxia:pom:) = 1.9
Requires:       mvn(org.apache.maven.shared:maven-artifact-transfer)
Requires:       ant-lib = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       plexus-classworlds
Requires:       plexus-cipher
Requires:       mvn(org.slf4j:jcl-over-slf4j)
Requires:       mvn(org.apache.maven.surefire:common-java5) = 3.0.0.M3
Requires:       config(ant-junit5) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.maven:maven-model:2.0)
Requires:       java-headless >= 1:1.7
Requires:       java-headless >= 1:1.6
Requires:       mvn(xml-apis:xml-apis)
Requires:       java-headless >= 1:1.8
Requires:       mvn(org.codehaus.plexus:plexus-interpolation)
Requires:       mvn(org.apache.maven:maven-artifact-manager)
Requires:       xerces-j2
Requires:       java-11-openjdk-devel
Requires:       (maven-surefire-provider-junit5 = 3.0.0~M3-4.mbi.20191105.1728.git.c359166 if junit5)
Requires:       mvn(commons-cli:commons-cli)
Requires:       mvn(com.google.guava:guava)
Requires:       mvn(com.google.code.findbugs:jsr305)
Requires:       mvn(jakarta-regexp:jakarta-regexp)
Requires:       mvn(org.apache.commons:commons-lang3)
Requires:       mvn(org.slf4j:slf4j-api) = 1.7.28
Requires:       atinject = 1-30.20100611svn86.mbi.20191105.1644.git.7f42990
Requires:       mvn(org.fusesource.jansi:jansi)
Requires:       config(ant-xz) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.maven:maven-model)
Requires:       coreutils
Requires:       mvn(org.apache.maven.doxia:doxia-module-xhtml)
Requires:       config(ant-apache-resolver) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       java_cup
Requires:       which
Requires:       mvn(commons-net:commons-net)
Requires:       mvn(org.ow2.asm:asm)
Requires:       xmvn-core = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Requires:       mvn(org.codehaus.plexus:plexus-bsh-factory)
Requires:       xml-commons-apis >= 1.4.01
Requires:       mvn(org.apache:apache-jar-resource-bundle)
Requires:       mvn(org.apache.ant:ant)
Requires:       xmvn-install
Requires:       mvn(org.codehaus.plexus:plexus-component-annotations) = 2.1.0
Requires:       config(ant-testutil) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.maven:maven-project)
Requires:       config(ant) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.fedoraproject.xmvn:xmvn-parent:pom:) = 4.0.0.SNAPSHOT
Requires:       mvn(org.codehaus.plexus:plexus-resources)
Requires:       osgi(org.apache.xml.serializer)
Requires:       config(maven-lib) = 1:3.6.2-2.mbi.20191106.1729.git.9f25715
Requires:       mvn(org.codehaus.mojo:build-helper-maven-plugin)
Requires:       mvn(org.easymock:easymock)
Requires:       javapackages-tools
Requires:       plexus-utils
Requires:       mvn(org.fedoraproject.xmvn:xmvn-api) = 4.0.0.SNAPSHOT
Requires:       javacc = 7.0.4-5.mbi.20191106.1646.git.e2e0c09
Requires:       mvn(org.apache.maven:maven-model:2.2.1)
Requires:       mvn(org.codehaus.plexus:plexus-archiver)
Requires:       mvn(org.apache.commons:commons-exec)
Requires:       mvn(org.beanshell:bsh)
Requires:       mvn(org.apache.maven:maven-profile) = 2.2.1
Requires:       mvn(org.apache.maven.shared:maven-common-artifact-filters)
Requires:       config(ant-commons-logging) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Requires:       mvn(org.apache.commons:commons-compress)
Requires:       jaxen = 0:1.2.0-2.mbi.20191105.1655.git.d775466
Requires:       plexus-sec-dispatcher
Requires:       mvn(com.google.inject.extensions:guice-assistedinject) = 4.2.2
Requires:       mvn(javax.inject:javax.inject) = 1
Requires:       mvn(org.apache.maven:maven-artifact)
Requires:       mvn(org.apache.maven.doxia:doxia-module-fml)
Requires:       mvn(org.codehaus.plexus:plexus-io)
Requires:       slf4j
Requires:       osgi(javax.xml)
Requires:       mvn(org.apache.maven:maven-artifact:2.2.1)
Requires:       mvn(net.bytebuddy:byte-buddy) = 1.10.3
Requires:       mvn(org.apache.ant:ant) = 1.10.7
Requires:       sisu
Requires:       mvn(xalan:xalan) = 2.7.2
Requires:       xmvn-resolve
Requires:       mvn(org.codehaus.plexus:plexus-component-metadata)

Provides:       mvn(apache:commons-logging-api:pom:) = 1.1
Provides:       mvn(org.slf4j:slf4j-jdk14) = 1.7.28
Provides:       maven-script-interpreter = 1.2-3.mbi.20191105.1726.git.1454e6e
Provides:       mvn(log4j:log4j:pom:1.2.16) = 1.2.17
Provides:       mvn(org.ow2.asm:asm-analysis:pom:) = 7.2
Provides:       mvn(xerces:xercesImpl) = 2.11.0
Provides:       mvn(org.sonatype.plugins:munge-maven-plugin) = 1.0
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-api) = 3.6.0
Provides:       maven-script = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       byte-buddy-maven-plugin = 1.10.3-1.mbi.20191121.1621.git.b106f94
Provides:       plexus-i18n = 1.0~beta.10-2.mbi.20191105.1737.git.dccd6ea
Provides:       maven-enforcer-rules = 3.0.0~M2-2.mbi.20191105.1706.git.535295d
Provides:       mvn(javax.servlet:javax.servlet-api:pom:) = 4.0.1
Provides:       mvn(org.apache.geronimo.specs:geronimo-annotation_1.0_spec) = 1.0
Provides:       xalan-j2-xsltc = 2.7.2-2.mbi.20191105.1741.git.cdb7c0f
Provides:       maven-script-ant = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       apache-commons-jxpath = 1.3-31.mbi.20191105.1639.git.4438b3d
Provides:       osgi(net.bytebuddy.byte-buddy-agent) = 1.10.3
Provides:       maven-doxia-module-fml = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       maven-enforcer = 3.0.0~M2-2.mbi.20191105.1706.git.535295d
Provides:       maven-source-plugin = 3.2.0-1.mbi.20191120.1615.git.364aa7c
Provides:       mvn(org.slf4j:slf4j-log4j12:pom:) = 1.7.28
Provides:       apache-commons-compress = 1.19-2.mbi.20191105.1638.git.d2b9a6c
Provides:       mvn(org.eclipse.sisu:org.eclipse.sisu.plexus:pom:) = 0.3.4
Provides:       mvn(org.sonatype.sisu.inject:guice-jndi:pom:) = 4.2.2
Provides:       osgi(log4j.over.slf4j) = 1.7.28
Provides:       mvn(org.apache.maven.doxia:doxia-module-apt) = 1.9
Provides:       mvn(org.apache.maven.wagon:wagon-file) = 3.3.4
Provides:       mvn(org.apache.maven.reporting:maven-reporting-api:pom:) = 3.0
Provides:       xmvn-subst = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.apache.maven.surefire:surefire-junit-platform:pom:) = 3.0.0.M3
Provides:       mvn(xerces:xerces) = 2.11.0
Provides:       mvn(org.apache:apache-license-header-resource-bundle:pom:) = 1.1
Provides:       httpcomponents-project = 11-2.mbi.20191105.1652.git.21431a6
Provides:       mvn(org.apache.httpcomponents:httpcore-nio:pom:) = 4.4.12
Provides:       mvn(org.apache.bcel:bcel) = 6.4.1
Provides:       config(ant-xz) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(net.bytebuddy:byte-buddy-agent:pom:) = 1.10.3
Provides:       mvn(cglib:cglib-sample) = 3.3.0
Provides:       mvn(org.codehaus.plexus:plexus-component-annotations) = 2.1.0
Provides:       mvn(commons-net:commons-net) = 3.6
Provides:       jdom-demo = 1.1.3-19.mbi.20191105.1658.git.7b444ea
Provides:       osgi(org.junit) = 4.12.0
Provides:       mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness:pom:) = 3.3.0
Provides:       mvn(org.fedoraproject.xmvn:xmvn-connector-aether) = 4.0.0.SNAPSHOT
Provides:       mvn(ant:ant-launcher:pom:) = 1.10.7
Provides:       mvn(com.jcraft:jsch:pom:) = 0.1.55
Provides:       xml-commons-apis-manual = 1.4.01-27.mbi.20191105.1742.git.5a0d310
Provides:       mvn(org.apache.maven.plugins:maven-shade-plugin:pom:) = 3.2.1
Provides:       mvn(org.fedoraproject.xmvn:xmvn-core) = 4.0.0.SNAPSHOT
Provides:       mvn(org.ow2.asm:asm-commons) = 7.2
Provides:       osgi(org.apache.commons.commons-exec) = 1.3.0
Provides:       mvn(org.apache.maven.plugins:maven-antrun-plugin) = 1.8
Provides:       mvn(org.apache.maven:maven-artifact:pom:2.0.7) = 2.2.1
Provides:       mvn(aopalliance:aopalliance:pom:) = 1.0
Provides:       mvn(org.apache.ant:ant-commons-logging) = 1.10.7
Provides:       mvn(org.sonatype.plugins:plugins-parent:pom:) = 8
Provides:       mvn(org.apache.maven.surefire:surefire-logger-api) = 3.0.0.M3
Provides:       mvn(org.junit.jupiter:junit-jupiter-params) = 5.5.2
Provides:       osgi(org.mockito) = 3.1.2
Provides:       mvn(plexus:plexus-utils) = 3.3.0
Provides:       munge-maven-plugin = 1.0-13.mbi.20191105.1729.git.0eb818a
Provides:       mvn(org.apache.maven.plugins:maven-source-plugin) = 3.2.0
Provides:       mvn(org.codehaus.plexus:plexus-ant-factory:pom:) = 1.0.alpha.2.1
Provides:       mvn(org.apache.commons:commons-logging-adapters) = 1.2
Provides:       xmvn-minimal = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       maven-doxia-modules = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.codehaus.plexus:plexus-i18n) = 1.0.beta.10
Provides:       maven-reporting-api = 1:3.0-16.mbi.20191105.1724.git.a75053d
Provides:       mvn(com.google.inject:guice) = 4.2.2
Provides:       mvn(com.google.inject.extensions:guice-servlet) = 4.2.2
Provides:       mvn(org.assertj:assertj-core:pom:) = 3.14.0
Provides:       mvn(org.apache.maven.plugins:maven-resources-plugin) = 3.1.0
Provides:       mvn(org.apache.maven.plugins:maven-surefire-plugin) = 3.0.0.M3
Provides:       mvn(org.apache.maven.resolver:maven-resolver-impl:pom:) = 1.4.1
Provides:       apache-commons-beanutils = 1.9.4-2.mbi.20191105.1638.git.26f0e53
Provides:       jaxp_parser_impl = 1.4
Provides:       mvn(cglib:cglib-full:pom:) = 3.3.0
Provides:       osgi(com.google.inject.jndi) = 4.2.2
Provides:       mvn(net.bytebuddy:byte-buddy-dep) = 1.10.3
Provides:       mvn(com.google.inject:guice-bom:pom:) = 4.2.2
Provides:       maven-plugin-testing-tools = 3.3.0-14.mbi.20191105.1708.git.7459d68
Provides:       mvn(org.apache.geronimo.specs:geronimo-servlet_3.0_spec:pom:) = 4.0.1
Provides:       mvn(org.slf4j:slf4j-jdk14:pom:) = 1.7.28
Provides:       mvn(org.sonatype.sisu.inject:guice-multibindings:pom:) = 4.2.2
Provides:       osgi(org.apache.xbean.reflect) = 4.14.0
Provides:       mvn(org.codehaus.modello:modello-plugin-stax:pom:) = 1.11
Provides:       mvn(org.slf4j:slf4j-simple::sources:) = 1.7.28
Provides:       osgi(org.opentest4j) = 1.2.0
Provides:       mvn(javax.inject:javax.inject-tck) = 1.1.SNAPSHOT
Provides:       mvn(com.jcraft:jzlib) = 1.1.3
Provides:       mvn(org.apache.maven.shared:maven-artifact-transfer:pom:) = 0.11.0
Provides:       mvn(jaxen:jaxen) = 1.2.0
Provides:       mvn(com.sun.mail:logging-mailhandler:pom:) = 1.6.2
Provides:       mvn(junit:junit:pom:) = 4.12
Provides:       mvn(org.apache.maven.plugin-tools:maven-script-ant) = 3.6.0
Provides:       mvn(org.fusesource.jansi:jansi:pom:) = 1.18
Provides:       mvn(org.apache.maven:maven-artifact:2.0.7) = 2.2.1
Provides:       mvn(org.apache.maven.plugins:maven-dependency-plugin) = 3.1.1
Provides:       jpackage-utils = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Provides:       mvn(org.apache.ant:ant-jsch:pom:) = 1.10.7
Provides:       mvn(commons-codec:commons-codec:pom:) = 1.13
Provides:       maven-mapping = 3.0.0-9.mbi.20191105.1707.git.554a74f
Provides:       mvn(org.eclipse.jetty.orbit:javax.mail.glassfish:pom:) = 1.6.2
Provides:       config(ant-apache-log4j) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.codehaus.modello:modello-plugin-jdom) = 1.11
Provides:       mvn(org.apache.maven.doxia:doxia-module-twiki) = 1.9
Provides:       mvn(com.google.guava:guava-testlib) = 28.1.jre
Provides:       jdepend-demo = 2.9.1-20.mbi.20191105.1656.git.ab16eb6
Provides:       mvn(regexp:regexp:pom:) = 1.5
Provides:       javapackages-config-maven-3.6 = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Provides:       ivy-local = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Provides:       osgi(slf4j.api) = 1.7.28
Provides:       xmlunit-placeholders = 2.6.3-2.mbi.20191105.1742.git.52471fc
Provides:       mvn(com.univocity:univocity-parsers) = 2.8.3
Provides:       bsh-manual = 2.0~b6-3.mbi.20191105.1645.git.b1ff550
Provides:       config(aqute-bnd) = 4.3.0-2.mbi.20191105.1643.git.4ceb7fb
Provides:       xz-java = 1.8-4.mbi.20191105.1742.git.246e918
Provides:       mvn(org.apache.maven.wagon:wagon:pom:) = 3.3.4
Provides:       mvn(org.codehaus.mojo:exec-maven-plugin:pom:) = 1.6.0
Provides:       maven-lib = 1:3.6.2-2.mbi.20191106.1729.git.9f25715
Provides:       config(ant-apache-regexp) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(commons-collections:commons-collections) = 3.2.2
Provides:       mvn(org.apache.maven.enforcer:enforcer:pom:) = 3.0.0.M2
Provides:       mvn(javax.inject:javax.inject:pom:) = 1
Provides:       mvn(org.apache.commons:commons-net) = 3.6
Provides:       osgi(com.beust.jcommander) = 1.78.0
Provides:       mvn(org.apache.commons:commons-net:pom:) = 3.6
Provides:       mvn(org.ow2.asm:asm-debug-all) = 7.2
Provides:       mvn(org.apache.maven:maven-compat:pom:) = 3.6.2
Provides:       mvn(org.apache.httpcomponents:httpclient) = 4.5.10
Provides:       mvn(org.apache.maven.doxia:doxia-module-twiki:pom:) = 1.9
Provides:       mvn(bsf:bsf:pom:) = 2.4.0
Provides:       osgi(org.apache.maven.resolver.connector.basic) = 1.4.1
Provides:       mvn(com.google.inject.extensions:extensions-parent:pom:) = 4.2.2
Provides:       mvn(org.eclipse.aether:aether-api:pom:) = 1.4.1
Provides:       jzlib-demo = 1.1.3-10.mbi.20191105.1700.git.af37656
Provides:       mvn(org.apache.maven.plugins:maven-source-plugin:pom:) = 3.2.0
Provides:       mvn(jdepend:jdepend:pom:) = 2.9.1
Provides:       mvn(org.apache.maven.plugin-testing:maven-test-tools:pom:) = 3.3.0
Provides:       apache-commons-cli = 1.4-6.mbi.20191105.1638.git.fa0d78c
Provides:       hamcrest = 2.2-2.mbi.20191105.1651.git.51c46d1
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-java:pom:) = 3.6.0
Provides:       mvn(aopalliance:aopalliance) = 1.0
Provides:       mvn(com.google.guava:guava-parent:pom:) = 28.1.jre
Provides:       apache-resource-bundles = 2-22.mbi.20191105.1643.git.5d93053
Provides:       mvn(org.apache.maven.shared:maven-filtering) = 3.1.1
Provides:       mvn(org.apache.maven.resolver:maven-resolver-util:pom:) = 1.4.1
Provides:       config(ant-javamail) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       maven-plugin-tools = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(org.apache.maven:maven-embedder) = 3.6.2
Provides:       mvn(org.osgi:osgi.core) = 7.0.0
Provides:       mvn(org.apache.maven.doxia:doxia-decoration-model:pom:) = 1.9.1
Provides:       glassfish-annotation-api = 1.2-15.mbi.20191105.1650.git.956e3e7
Provides:       mvn(org.apache.ant:ant-jdepend:pom:) = 1.10.7
Provides:       mvn(org.testng:testng:pom:) = 7.0.0
Provides:       mvn(org.apache.ant:ant-junit4:pom:) = 1.10.7
Provides:       mvn(org.ow2:ow2:pom:) = 1.5
Provides:       mvn(jakarta.enterprise:jakarta.enterprise.cdi-api) = 2.0.1
Provides:       mvn(org.apache.ant:ant-imageio) = 1.10.7
Provides:       osgi(aopalliance) = 1.0
Provides:       osgi(jul.to.slf4j) = 1.7.28
Provides:       mvn(biz.aQute.bnd:bnd-baseline-maven-plugin) = 4.3.0
Provides:       xerces-j2 = 2.12.0-4.mbi.20191105.1741.git.67d57f8
Provides:       maven-doxia-module-twiki = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.apache.maven.surefire:surefire-junit3) = 3.0.0.M3
Provides:       mvn(velocity:velocity) = 1.7
Provides:       mvn(org.easymock:easymock-parent:pom:) = 4.0.2
Provides:       osgi-core = 7.0.0-4.mbi.20191105.1732.git.186050f
Provides:       felix-parent = 6-2.mbi.20191105.1647.git.c96b6ff
Provides:       mvn(org.sonatype.sisu:sisu-inject-plexus:pom:) = 0.3.4
Provides:       mvn(org.junit.platform:junit-platform-suite-api:pom:) = 1.5.2
Provides:       mvn(org.apache.maven:maven-resolver-provider:pom:) = 3.6.2
Provides:       maven-doxia-module-rtf = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.apache.maven.shared:maven-mapping) = 3.0.0
Provides:       guice-jmx = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       osgi(org.apiguardian) = 1.1.0
Provides:       mvn(org.xmlunit:xmlunit-legacy:pom:) = 2.6.3
Provides:       mvn(org.testng:testng:pom:jdk15:) = 7.0.0
Provides:       mvn(org.junit.vintage:junit-vintage-engine:pom:) = 5.5.2
Provides:       mvn(apache:commons-logging-api) = 1.1
Provides:       google-guice = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       slf4j = 1.7.28-2.mbi.20191105.1738.git.96388bb
Provides:       byaccj = 1.15-19.mbi.20191105.1645.git.9670f89
Provides:       osgi(org.junit.jupiter.params) = 5.5.2
Provides:       maven-enforcer-api = 3.0.0~M2-2.mbi.20191105.1706.git.535295d
Provides:       mvn(org.apache.ant:ant-javamail) = 1.10.7
Provides:       mvn(org.osgi:org.osgi.annotation:pom:) = 7.0.0
Provides:       mvn(org.codehaus.modello:modello-plugin-java:pom:) = 1.11
Provides:       mvn(org.apache.commons:commons-beanutils:pom:) = 1.9.4
Provides:       maven-doxia-module-docbook-simple = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       maven-plugin-tools-annotations = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       slf4j-jcl = 1.7.28-2.mbi.20191105.1738.git.96388bb
Provides:       mvn(org.sonatype.forge:forge-parent:pom:) = 38
Provides:       javapackages-tools = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Provides:       mvn(org.apache.ant:ant-apache-xalan2:pom:) = 1.10.7
Provides:       mvn(org.codehaus.plexus:containers-component-api) = 2.1.0
Provides:       mvn(org.fedoraproject.xmvn:xmvn-api:pom:) = 4.0.0.SNAPSHOT
Provides:       osgi(com.google.inject.tools.jmx) = 4.2.2
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-annotations:pom:) = 3.6.0
Provides:       httpcomponents-core = 4.4.12-2.mbi.20191105.1652.git.8bdac8f
Provides:       mvn(org.slf4j:jcl-over-slf4j:pom:) = 1.7.28
Provides:       mvn(org.apache.maven.resolver:maven-resolver-transport-wagon:pom:) = 1.4.1
Provides:       osgi(org.jsoup) = 1.12.1
Provides:       osgi(org.objectweb.asm.util) = 7.2.0
Provides:       mvn(org.apache.maven.surefire:common-java5:pom:) = 3.0.0.M3
Provides:       mvn(org.apache.maven.plugins:maven-enforcer-plugin) = 3.0.0.M2
Provides:       mvn(commons-beanutils:commons-beanutils-core) = 1.9.4
Provides:       jzlib = 1.1.3-10.mbi.20191105.1700.git.af37656
Provides:       mvn(org.jboss.spec.javax.interceptor:jboss-interceptors-api_1.2_spec:pom:) = 1.0.0.Final
Provides:       osgi(org.apache.velocity) = 1.7
Provides:       osgi(org.apache.xml.resolver) = 1.2.0
Provides:       felix-utils = 1.11.2-2.mbi.20191105.1648.git.f558821
Provides:       mvn(org.codehaus.plexus:plexus-bsh-factory) = 1.0.alpha.7
Provides:       mvn(org.codehaus.modello:modello-plugin-xsd) = 1.11
Provides:       objenesis = 3.1-2.mbi.20191105.1730.git.17beaa4
Provides:       mvn(org.apache.maven:maven-project:pom:) = 2.2.1
Provides:       osgi(org.apache.maven.resolver.api) = 1.4.1
Provides:       apache-commons-net = 3.6-5.mbi.20191105.1639.git.2e04c28
Provides:       plexus-containers-container-default = 2.1.0-1.mbi.20191120.1104.git.38f9b8e
Provides:       mvn(org.fedoraproject.xmvn:xmvn-subst:pom:) = 4.0.0.SNAPSHOT
Provides:       mvn(jakarta-regexp:jakarta-regexp) = 1.5
Provides:       guice-assistedinject = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       mvn(com.jcraft:jzlib:pom:) = 1.1.3
Provides:       mvn(oro:oro) = 2.0.8
Provides:       osgi(com.thoughtworks.qdox) = 1.6.3
Provides:       apache-commons-io = 1:2.6-5.mbi.20191105.1638.git.9317d85
Provides:       mvn(org.glassfish:legal:pom:) = 1.1
Provides:       mvn(org.apache.commons:commons-io:pom:) = 2.6
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-java) = 3.6.0
Provides:       maven-plugin-bundle = 4.2.1-2.mbi.20191105.1707.git.be90356
Provides:       mvn(org.osgi:osgi.cmpn:pom:) = 7.0.0
Provides:       maven-invoker = 3.0.1-2.mbi.20191105.1707.git.298f3d1
Provides:       byte-buddy-parent = 1.10.3-1.mbi.20191121.1621.git.b106f94
Provides:       osgi(com.sun.mail.android-activation) = 1.6.2
Provides:       mvn(org.apache.commons:commons-beanutils-bean-collections:pom:) = 1.9.4
Provides:       mvn(org.codehaus.modello:modello-maven-plugin) = 1.11
Provides:       mvn(net.java:jvnet-parent:pom:) = 5
Provides:       mvn(org.apache.ant:ant-apache-bcel) = 1.10.7
Provides:       mvn(org.codehaus.plexus:plexus-component-factories:pom:) = 1.0.alpha.11
Provides:       mvn(org.jsr-305:ri) = 0.1.SNAPSHOT
Provides:       javapackages-filesystem = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-model:pom:) = 3.6.0
Provides:       mvn(org.codehaus.modello:modello-plugins:pom:) = 1.11
Provides:       mvn(org.osgi:osgi.annotation) = 7.0.0
Provides:       osgi(org.objenesis) = 3.1.0
Provides:       mvn(org.apache.commons:commons-cli:pom:) = 1.4
Provides:       mvn(org.apache.geronimo.specs:geronimo-annotation_1.3_spec:pom:) = 1.0
Provides:       mvn(org.sonatype.sisu.inject:guice-throwingproviders) = 4.2.2
Provides:       mvn(log4j:log4j:1.2.15) = 1.2.17
Provides:       jul-to-slf4j = 1.7.28-2.mbi.20191105.1738.git.96388bb
Provides:       mvn(org.apache.commons:commons-beanutils-core) = 1.9.4
Provides:       plexus-velocity = 1.2-6.mbi.20191105.1737.git.32f2b7f
Provides:       mvn(org.apache.httpcomponents:httpclient:pom:) = 4.5.10
Provides:       mvn(org.apiguardian:apiguardian-api:pom:) = 1.1.0
Provides:       xalan-j2-manual = 2.7.2-2.mbi.20191105.1741.git.cdb7c0f
Provides:       xmlunit-core = 2.6.3-2.mbi.20191105.1742.git.52471fc
Provides:       mvn(org.slf4j:jul-to-slf4j:pom:) = 1.7.28
Provides:       mvn(org.codehaus.plexus:plexus-component-metadata:pom:) = 2.1.0
Provides:       maven-doxia-tools = 1.9.1-2.mbi.20191105.1706.git.9ed7e44
Provides:       mvn(javax.annotation:javax.annotation-api:pom:) = 1.2
Provides:       osgi(com.sun.mail.smtp) = 1.6.2
Provides:       mvn(org.jdom:jdom2) = 2.0.6
Provides:       mvn(org.apache.ant:ant-nodeps) = 1.10.7
Provides:       osgi(java_cup.runtime) = 0.11.0
Provides:       mvn(org.junit.jupiter:junit-jupiter-api) = 5.5.2
Provides:       mvn(org.apache.maven.wagon:wagon-http::shaded:) = 3.3.4
Provides:       byte-buddy = 1.10.3-1.mbi.20191121.1621.git.b106f94
Provides:       config(ant) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       slf4j-manual = 1.7.28-2.mbi.20191105.1738.git.96388bb
Provides:       mvn(org.codehaus.modello:modello-plugin-xpp3) = 1.11
Provides:       mvn(org.jsoup:jsoup) = 1.12.1
Provides:       mvn(org.apache.maven:maven-aether-provider) = 3.6.2
Provides:       mvn(net.bytebuddy:byte-buddy-agent) = 1.10.3
Provides:       mvn(org.apache.maven.doxia:doxia-module-docbook-simple) = 1.9
Provides:       ant-apache-bsf = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(com.beust:jcommander:pom:) = 1.78
Provides:       maven = 1:3.6.2-2.mbi.20191106.1729.git.9f25715
Provides:       mvn(java_cup:java_cup-runtime) = 0.11b
Provides:       mvn(org.apache.ant:ant-imageio:pom:) = 1.10.7
Provides:       osgi(jakarta.enterprise.cdi-api) = 2.0.1
Provides:       mvn(org.apache.maven:maven-builder-support) = 3.6.2
Provides:       mvn(org.assertj:assertj-core) = 3.14.0
Provides:       testng = 7.0.0-2.mbi.20191105.1741.git.979ced6
Provides:       osgi(org.assertj.core) = 3.14.0
Provides:       plexus-build-api = 0.0.7-22.mbi.20191105.1733.git.e03daa0
Provides:       maven-doxia-module-confluence = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(com.sun.mail:logging-mailhandler) = 1.6.2
Provides:       mvn(org.apache.commons:commons-logging-api) = 1.1
Provides:       mvn(org.apache.geronimo.specs:specs:pom:) = 1.6
Provides:       mvn(org.tukaani:xz:pom:) = 1.8
Provides:       mvn(log4j:log4j:12) = 1.2.17
Provides:       xml-commons-apis = 1.4.01-27.mbi.20191105.1742.git.5a0d310
Provides:       maven-remote-resources-plugin = 1.6.0-2.mbi.20191105.1723.git.ed49ffa
Provides:       mvn(org.apache.maven:maven-model:2.0.6) = 2.2.1
Provides:       mvn(org.apache.maven.plugins:maven-failsafe-plugin) = 3.0.0.M3
Provides:       ant-javamail = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       velocity-demo = 1.7-26.mbi.20191105.1741.git.d7016da
Provides:       mvn(org.apache.ant:ant-launcher:pom:) = 1.10.7
Provides:       osgi(org.junit.jupiter.migrationsupport) = 5.5.2
Provides:       mvn(net.java.dev.javacc:javacc) = 7.0.4
Provides:       maven-archiver = 3.5.0-1.mbi.20191120.1050.git.b393f41
Provides:       mvn(com.thoughtworks.qdox:qdox) = 2.0.M10
Provides:       mvn(org.apache.maven:maven-model-builder) = 3.6.2
Provides:       mvn(org.apache.maven.doxia:doxia-doc-renderer) = 1.9.1
Provides:       mvn(org.apache.geronimo.specs:geronimo-annotation_1.0_spec:pom:) = 1.0
Provides:       maven-model = 2.2.1-64.mbi.20191105.1728.git.4c3f570
Provides:       maven-shared-io = 1:3.0.0-7.mbi.20191105.1727.git.39ec72e
Provides:       mvn(cglib:cglib-nodep:pom:) = 3.3.0
Provides:       mvn(xerces:dom3-xml-apis) = 1.3.04
Provides:       log4j-over-slf4j = 1.7.28-2.mbi.20191105.1738.git.96388bb
Provides:       mvn(org.apache:apache-license-header-resource-bundle) = 1.1
Provides:       mvn(xmlunit:xmlunit:pom:) = 2.6.3
Provides:       slf4j-log4j12 = 1.7.28-2.mbi.20191105.1738.git.96388bb
Provides:       mvn(org.xmlunit:xmlunit-core) = 2.6.3
Provides:       mvn(org.apache.maven.plugins:maven-failsafe-plugin:pom:) = 3.0.0.M3
Provides:       spec-version-maven-plugin = 1.2-13.mbi.20191105.1741.git.7d7a7bd
Provides:       mvn(org.apache.commons:commons-compress) = 1.19
Provides:       mvn(org.codehaus.plexus:plexus-compiler-manager) = 2.8.5
Provides:       jaxen-demo = 1.2.0-2.mbi.20191105.1655.git.d775466
Provides:       mvn(org.apache.maven.wagon:wagon-http) = 3.3.4
Provides:       mvn(com.google.inject:guice-parent:pom:) = 4.2.2
Provides:       mvn(ant:ant-launcher) = 1.10.7
Provides:       maven-resolver = 1.4.1-2.mbi.20191106.1729.git.b684915
Provides:       maven-doxia = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(biz.aQute.bnd:biz.aQute.bnd) = 4.3.0
Provides:       mvn(org.objenesis:objenesis) = 3.1
Provides:       mvn(org.apache.geronimo.specs:geronimo-jms_1.1_spec) = 1.1.1
Provides:       mvn(com.google.inject:guice:pom:) = 4.2.2
Provides:       guice-servlet = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       maven-doxia-module-apt = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.apache.maven:maven-model:pom:2.2.1) = 2.2.1
Provides:       javapackages-local = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Provides:       mvn(org.apache.maven.shared:maven-reporting-api) = 3.0
Provides:       httpcomponents-client = 4.5.10-2.mbi.20191105.1651.git.48ebbe0
Provides:       mvn(javax.enterprise:cdi-api:pom:) = 2.0.1
Provides:       mvn(org.fedoraproject.xmvn:xmvn-bisect:pom:) = 4.0.0.SNAPSHOT
Provides:       mvn(org.apache.maven.wagon:wagon-http:pom:) = 3.3.4
Provides:       mvn(org.apache.geronimo.specs:geronimo-annotation_1.3_spec) = 1.0
Provides:       mvn(org.apache.maven.doxia:doxia-sink-api) = 1.9
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-beanshell) = 3.6.0
Provides:       mvn(org.codehaus.plexus:containers-component-api:pom:) = 2.1.0
Provides:       osgi(org.xmlunit.xmlunit-placeholders) = 2.6.3
Provides:       mvn(org.apache.maven.shared:maven-dependency-tree:pom:) = 3.0.1
Provides:       plexus-utils = 3.3.0-2.mbi.20191105.1737.git.38a5ef1
Provides:       mvn(org.slf4j:slf4j-nop:pom:) = 1.7.28
Provides:       mvn(org.apache.maven.shared:maven-artifact-resolver) = 1.0
Provides:       mvn(com.sun.mail:javax.mail:pom:) = 1.6.2
Provides:       mvn(xalan:serializer) = 2.7.2
Provides:       maven-monitor = 2.2.1-64.mbi.20191105.1728.git.4c3f570
Provides:       plexus-bsh-factory = 1.0~alpha.7-2.mbi.20191105.1733.git.25acb9f
Provides:       mvn(org.fedoraproject.xmvn:xmvn-connector-aether:pom:) = 4.0.0.SNAPSHOT
Provides:       mvn(org.apache.maven.wagon:wagon-http-shared:pom:) = 3.3.4
Provides:       mvn(commons-beanutils:commons-beanutils:pom:) = 1.9.4
Provides:       osgi(org.fusesource.jansi) = 1.18.0
Provides:       osgi(osgi.annotation) = 7.0.0
Provides:       mvn(org.jboss:jboss-parent:pom:) = 20
Provides:       mvn(org.codehaus.modello:modello-plugin-java) = 1.11
Provides:       plexus-resources = 1.1.0-2.mbi.20191105.1737.git.d2f6106
Provides:       mvn(org.apache-extras.beanshell:bsh:pom:) = 2.0b6
Provides:       mvn(org.glassfish.build:spec-version-maven-plugin:pom:) = 1.2
Provides:       config(ant-apache-resolver) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       java_cup-manual = 1:0.11b-10.mbi.20191105.1654.git.e2f04fb
Provides:       mvn(xerces:xmlParserAPIs:pom:) = 2.11.0
Provides:       mvn(org.apache.maven.shared:maven-script-interpreter:pom:) = 1.2
Provides:       mvn(org.apache.maven.doxia:doxia-module-latex) = 1.9
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-beanshell:pom:) = 3.6.0
Provides:       mvn(apache:bcel:pom:) = 6.4.1
Provides:       osgi(com.google.guava.failureaccess) = 1.0.1
Provides:       mvn(biz.aQute.bnd:biz.aQute.bndlib:pom:) = 4.3.0
Provides:       mvn(xml-apis:xml-apis-ext) = 1.3.04
Provides:       javacc = 7.0.4-5.mbi.20191106.1646.git.e2e0c09
Provides:       mvn(org.jdom:jdom2:pom:) = 2.0.6
Provides:       jsoup = 1.12.1-2.mbi.20191105.1659.git.d7def71
Provides:       osgi(org.apache.xerces) = 2.12.0
Provides:       mvn(org.codehaus.plexus:plexus-io) = 3.2.0
Provides:       mvn(apache:xerces-j2) = 2.11.0
Provides:       mvn(com.univocity:univocity-parsers:pom:) = 2.8.3
Provides:       mvn(org.apache.ant:ant) = 1.10.7
Provides:       mvn(org.sonatype.spice:spice-parent:pom:) = 26
Provides:       mvn(org.junit.platform:junit-platform-commons:pom:) = 1.5.2
Provides:       mvn(org.eclipse.aether:aether-spi) = 1.4.1
Provides:       mvn(org.apache.maven.doxia:doxia-module-rtf:pom:) = 1.9
Provides:       mvn(org.apache.ant:ant-bootstrap) = 1.10.7
Provides:       ant-junit = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.junit.platform:junit-platform-launcher:pom:) = 1.5.2
Provides:       mvn(org.codehaus.plexus:plexus-classworlds) = 2.6.0
Provides:       mvn(xerces:xmlParserAPIs) = 2.11.0
Provides:       mvn(org.apache.maven:maven-builder-support:pom:) = 3.6.2
Provides:       mvn(org.apache.maven.shared:maven-shared-io) = 3.0.0
Provides:       mvn(org.apache.ant:ant-junit:pom:) = 1.10.7
Provides:       osgi(org.apache.commons.commons-collections) = 3.2.2
Provides:       mvn(org.apache.maven.surefire:surefire-providers:pom:) = 3.0.0.M3
Provides:       mvn(org.apache.maven.surefire:common-junit4) = 3.0.0.M3
Provides:       mvn(org.apache.ant:ant-apache-regexp:pom:) = 1.10.7
Provides:       mvn(org.apache.maven:maven-artifact:2.0.2) = 2.2.1
Provides:       mvn(org.codehaus.mojo:javacc-maven-plugin:pom:) = 2.6
Provides:       mvn(de.jflex:jflex) = 1.7.0
Provides:       mvn(org.fedoraproject.xmvn:xmvn-connector-ivy:pom:) = 4.0.0.SNAPSHOT
Provides:       mvn(org.codehaus.modello:modello-plugin-converters) = 1.11
Provides:       byaccj(x86-64) = 1.15-19.mbi.20191105.1645.git.9670f89
Provides:       mvn(org.apache.commons:commons-logging:pom:) = 1.2
Provides:       mvn(org.easymock:easymock-test-testng) = 4.0.2
Provides:       mvn(org.sonatype.sisu.inject:guice-jmx) = 4.2.2
Provides:       mvn(oro:oro:pom:) = 2.0.8
Provides:       mvn(org.apache.geronimo.specs:geronimo-annotation_1.1_spec:pom:) = 1.0
Provides:       mvn(org.codehaus.plexus:plexus-compiler-csharp:pom:) = 2.8.5
Provides:       mvn(com.sun.mail:android:pom:) = 1.6.2
Provides:       fusesource-pom = 1.12-2.mbi.20191105.1648.git.40af3c2
Provides:       mvn(org.apache.maven.doxia:doxia-module-docbook-simple:pom:) = 1.9
Provides:       mvn(org.apache.maven.plugins:maven-clean-plugin:pom:) = 3.1.0
Provides:       mvn(org.junit.platform:junit-platform-runner) = 1.5.2
Provides:       mvn(org.apache.ant:ant-apache-oro) = 1.10.7
Provides:       mvn(org.apache.ant:ant-apache-log4j) = 1.10.7
Provides:       mvn(org.apache.maven.resolver:maven-resolver-util) = 1.4.1
Provides:       mvn(org.xmlunit:xmlunit-assertj:pom:) = 2.6.3
Provides:       osgi(javax.annotation-api) = 1.2
Provides:       mvn(org.codehaus.modello:modello-maven-plugin:pom:) = 1.11
Provides:       mvn(log4j:log4j:1.2.12) = 1.2.17
Provides:       osgi(org.apache.oro) = 2.0.8
Provides:       mvn(javax.enterprise:cdi-api) = 2.0.1
Provides:       mvn(org.apache.maven.shared:maven-dependency-tree) = 3.0.1
Provides:       mvn(org.apache.maven.plugin-testing:maven-plugin-testing:pom:) = 3.3.0
Provides:       mvn(com.sun.mail:javax.mail) = 1.6.2
Provides:       mvn(org.apache.commons:commons-jxpath:pom:) = 1.3
Provides:       mvn(org.codehaus.plexus:plexus-component-annotations:pom:) = 2.1.0
Provides:       mvn(biz.aQute:bndlib) = 4.3.0
Provides:       mvn(org.sonatype.oss:oss-parent:pom:) = 7
Provides:       osgi(org.apache.maven.resolver.spi) = 1.4.1
Provides:       maven-jar-plugin = 3.2.0-1.mbi.20191120.1535.git.f7d146e
Provides:       mvn(org.eclipse.jetty.orbit:javax.servlet:pom:) = 4.0.1
Provides:       geronimo-jms = 1.1.1-27.mbi.20191105.1649.git.0d1b15b
Provides:       apache-commons-collections = 3.2.2-13.mbi.20191105.1638.git.674a125
Provides:       mvn(antlr:antlr:pom:) = 2.7.7
Provides:       maven-shared-plugin-tools-java = 0:3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       maven-local = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Provides:       mvn(org.apache.maven.doxia:doxia-core:pom:) = 1.9
Provides:       mvn(com.sun.mail:smtp) = 1.6.2
Provides:       mvn(org.apache.maven.doxia:doxia-tools:pom:) = 33
Provides:       mvn(cglib:cglib) = 3.3.0
Provides:       mvn(org.apache.maven:maven:pom:) = 3.6.2
Provides:       osgi(org.apache.commons.compress) = 1.19.0
Provides:       mvn(org.codehaus.modello:modello-plugin-converters:pom:) = 1.11
Provides:       mvn(xml-apis:xml-apis:pom:) = 2.0.2
Provides:       mvn(javax.servlet:servlet-api:pom:) = 4.0.1
Provides:       maven-plugin-testing = 3.3.0-14.mbi.20191105.1708.git.7459d68
Provides:       mvn(org.easymock:easymock) = 4.0.2
Provides:       plexus-containers-component-annotations = 2.1.0-1.mbi.20191120.1104.git.38f9b8e
Provides:       mvn(log4j:log4j:1.2.17) = 1.2.17
Provides:       mockito = 3.1.2-2.mbi.20191105.1728.git.5d34ecb
Provides:       mvn(org.sonatype.plugins:sisu-maven-plugin:pom:) = 0.3.4
Provides:       mvn(com.google.guava:guava-testlib:pom:) = 28.1.jre
Provides:       mvn(org.junit.platform:junit-platform-engine) = 1.5.2
Provides:       osgi(org.codehaus.plexus.component-annotations) = 2.1.0
Provides:       mvn(org.apache.maven.shared:maven-dependency-analyzer) = 1.11.1
Provides:       mvn(javax.mail:mail) = 1.6.2
Provides:       mvn(org.codehaus.modello:modello-plugin-xml:pom:) = 1.11
Provides:       jsch = 0.1.55-3.mbi.20191105.1659.git.74ebf19
Provides:       mvn(org.eclipse.aether:aether-api) = 1.4.1
Provides:       mvn(org.codehaus.modello:modello-plugin-dom4j) = 1.11
Provides:       maven-shared-plugin-tools-model = 0:3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(org.apache.ant:ant-apache-regexp) = 1.10.7
Provides:       bundled(objectweb-asm) = 1.3.6
Provides:       maven-plugin-tools-model = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(org.junit.platform:junit-platform-runner:pom:) = 1.5.2
Provides:       mvn(org.fedoraproject.xmvn:xmvn-parent:pom:) = 4.0.0.SNAPSHOT
Provides:       mvn(net.sf.cglib:cglib:pom:) = 3.3.0
Provides:       mvn(org.apache.maven.plugins:maven-resources-plugin:pom:) = 3.1.0
Provides:       mvn(org.apache.maven.doxia:doxia-test-docs:pom:) = 1.9
Provides:       bsh = 2.0~b6-3.mbi.20191105.1645.git.b1ff550
Provides:       mvn(org.codehaus.plexus:plexus-compiler-api:pom:) = 2.8.5
Provides:       mvn(org.apache.maven.resolver:maven-resolver-impl) = 1.4.1
Provides:       mvn(org.apache.maven:maven-artifact:2.0.8) = 2.2.1
Provides:       mvn(log4j:log4j:pom:12) = 1.2.17
Provides:       mvn(org.ow2.asm:asm-tree:pom:) = 7.2
Provides:       xmvn-tools-pom = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-model) = 3.6.0
Provides:       mvn(xalan:serializer:pom:) = 2.7.2
Provides:       osgi(org.apache.httpcomponents.httpcore-nio) = 4.4.12
Provides:       config(ant-apache-oro) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.ow2.asm:asm-all) = 7.2
Provides:       geronimo-parent-poms = 1.6-27.mbi.20191105.1650.git.ecf1d47
Provides:       mvn(org.codehaus.plexus:plexus-java:pom:) = 0.9.10
Provides:       mvn(org.junit.jupiter:junit-jupiter) = 5.5.2
Provides:       plexus-ant-factory = 1.0~alpha.2.1-2.mbi.20191105.1733.git.a2017dd
Provides:       mvn(org.codehaus.plexus:plexus-i18n:pom:) = 1.0.beta.10
Provides:       mvn(org.apache.maven.surefire:surefire-junit4) = 3.0.0.M3
Provides:       mvn(org.apache.maven.shared:maven-test-tools:pom:) = 3.3.0
Provides:       mvn(org.apache.maven.shared:maven-plugin-testing-harness:pom:) = 3.3.0
Provides:       xmlunit-legacy = 2.6.3-2.mbi.20191105.1742.git.52471fc
Provides:       osgi(net.sf.cglib.core) = 3.3.0
Provides:       javacc-demo = 7.0.4-5.mbi.20191106.1646.git.e2e0c09
Provides:       osgi(com.sun.mail.imap) = 1.6.2
Provides:       mvn(org.apache.maven:maven-toolchain) = 2.2.1
Provides:       mvn(org.codehaus.plexus:plexus-languages:pom:) = 0.9.10
Provides:       osgi(org.apache.httpcomponents.httpcore) = 4.4.12
Provides:       mvn(biz.aQute.bnd:bnd-baseline-maven-plugin:pom:) = 4.3.0
Provides:       mvn(cglib:cglib:pom:) = 3.3.0
Provides:       mvn(org.apache.maven.plugins:maven-assembly-plugin:pom:) = 3.2.0
Provides:       osgi(com.sun.mail.gimap) = 1.6.2
Provides:       mvn(org.xmlunit:xmlunit-core:pom:) = 2.6.3
Provides:       jakarta-oro = 2.0.8-25.mbi.20191105.1652.git.59de9a9
Provides:       sisu = 0.3.4-1.mbi.20191106.1723.git.a9ccd00
Provides:       osgi(org.objectweb.asm) = 7.2.0
Provides:       isorelax = 1:0-0.25.release20050331.mbi.20191105.1652.git.c62c63f
Provides:       mvn(org.apache.ant:ant-commons-logging:pom:) = 1.10.7
Provides:       antlr = 2.7.7-58.mbi.20191105.1638.git.7aa674e
Provides:       mvn(org.apache.ant:ant-junit) = 1.10.7
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-annotations:pom:) = 3.6.0
Provides:       mvn(biz.aQute.bnd:bnd-baseline-maven-plugin::sources:) = 4.3.0
Provides:       maven-shared-utils = 3.2.1-0.3.mbi.20191105.1727.git.d32376c
Provides:       mvn(org.apache.ant:ant-launcher) = 1.10.7
Provides:       mvn(org.fedoraproject.xmvn:xmvn-bisect) = 4.0.0.SNAPSHOT
Provides:       mvn(org.apache.geronimo.specs:geronimo-servlet_3.0_spec) = 4.0.1
Provides:       mvn(com.sun.mail:all:pom:) = 1.6.2
Provides:       antlr-C++(x86-64) = 2.7.7-58.mbi.20191105.1638.git.7aa674e
Provides:       mvn(org.apache.maven.enforcer:enforcer-rules:pom:) = 3.0.0.M2
Provides:       mvn(org.apache.maven:maven-archiver:pom:) = 3.5.0
Provides:       maven-shared-plugin-tools-api = 0:3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(biz.aQute:bnd:pom:) = 4.3.0
Provides:       maven-verifier = 1.6-8.mbi.20191105.1728.git.e96e1e8
Provides:       mvn(org.codehaus.plexus:plexus-utils:pom:) = 3.3.0
Provides:       osgi(org.apache.geronimo.specs.geronimo-annotation_1.3_spec) = 1.0.0
Provides:       mvn(biz.aQute.bnd:bnd-maven-plugin) = 4.3.0
Provides:       mvn(org.apache.maven.surefire:surefire-booter) = 3.0.0.M3
Provides:       mvn(org.codehaus.plexus:plexus-components:pom:) = 4.0
Provides:       mvn(org.codehaus.mojo:mojo:pom:) = 40
Provides:       mvn(org.slf4j:slf4j-log4j12::sources:) = 1.7.28
Provides:       mvn(org.apache.maven.surefire:surefire-its) = 3.0.0.M3
Provides:       mvn(org.apache.maven.surefire:surefire-testng:pom:) = 3.0.0.M3
Provides:       mvn(xmlunit:xmlunit) = 2.6.3
Provides:       mvn(biz.aQute.bnd:bnd) = 4.3.0
Provides:       mvn(net.java.dev.javacc:javacc:pom:) = 7.0.4
Provides:       mvn(biz.aQute:bndlib:pom:) = 4.3.0
Provides:       maven-artifact-transfer = 1:0.11.0-1.mbi.20191105.1825.git.cbdd922
Provides:       mvn(apache:commons-logging-adapters) = 1.2
Provides:       mvn(org.codehaus.plexus:plexus-compilers:pom:) = 2.8.5
Provides:       mvn(net.bytebuddy:byte-buddy-parent:pom:) = 1.10.3
Provides:       jaxp_transform_impl
Provides:       mvn(org.apache.geronimo.specs:geronimo-jms_1.1_spec:pom:) = 1.1.1
Provides:       bsf = 2.4.0-32.mbi.20191105.1644.git.14b96dd
Provides:       mvn(javax.mail:javax.mail-api:pom:) = 1.6.2
Provides:       java-devel = 1:11
Provides:       osgi-annotation = 7.0.0-3.mbi.20191105.1732.git.499f1f8
Provides:       mvn(org.apache.commons:commons-exec:pom:) = 1.3
Provides:       mvn(org.apache.maven.shared:maven-verifier:pom:) = 1.6
Provides:       mvn(bsh:bsh-bsf:pom:) = 2.0b6
Provides:       osgi(org.apache.commons.commons-net) = 3.6.0
Provides:       mvn(org.apache.maven.doxia:doxia-module-xhtml:pom:) = 1.9
Provides:       mvn(org.objenesis:objenesis:pom:) = 3.1
Provides:       mvn(javax.annotation:jsr250-api) = 1.0
Provides:       mvn(org.apache.maven.plugin-tools:maven-script-ant:pom:) = 3.6.0
Provides:       maven-clean-plugin = 3.1.0-4.mbi.20191105.1703.git.94e843a
Provides:       mvn(org.codehaus.plexus:plexus-ant-factory) = 1.0.alpha.2.1
Provides:       mvn(apache:ant:pom:) = 1.10.7
Provides:       mvn(com.google.inject.extensions:guice-multibindings:pom:) = 4.2.2
Provides:       mvn(org.apache.maven:maven-settings:pom:2.2.1) = 2.2.1
Provides:       mvn(classworlds:classworlds:pom:) = 2.6.0
Provides:       mvn(commons:commons-compress:pom:) = 1.19
Provides:       mvn(org.apache.geronimo.specs:geronimo-annotation_1.1_spec) = 1.0
Provides:       mvn(org.jdom:jdom2-junit) = 2.0.6
Provides:       mvn(org.apache.maven.doxia:doxia-modules:pom:) = 1.9
Provides:       osgi(org.apache.commons.commons-logging.adapters) = 1.2.0
Provides:       mvn(org.codehaus.modello:modello-plugin-xsd:pom:) = 1.11
Provides:       ant-jsch = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.maven:maven-project) = 2.2.1
Provides:       mvn(org.apache:apache-incubator-disclaimer-resource-bundle) = 1.1
Provides:       mvn(org.apache.maven.resolver:maven-resolver-api:pom:) = 1.4.1
Provides:       mvn(javax.mail:javax.mail-api) = 1.6.2
Provides:       mvn(net.bytebuddy:byte-buddy) = 1.10.3
Provides:       mvn(xerces:dom3-xml-apis:pom:) = 1.3.04
Provides:       mvn(org.apache.maven:maven-settings:pom:) = 3.6.2
Provides:       mvn(org.codehaus.modello:modello-plugin-xdoc) = 1.11
Provides:       mvn(org.vafer:jdependency:pom:) = 1.2
Provides:       mvn(org.apache.maven.shared:maven-shared-utils) = 3.2.1
Provides:       plexus-components-pom = 4.0-2.mbi.20191105.1736.git.c2be4f9
Provides:       maven-plugin-descriptor = 2.2.1-64.mbi.20191105.1728.git.4c3f570
Provides:       plexus-compiler-pom = 2.8.5-3.mbi.20191105.1734.git.2388113
Provides:       osgi(org.jboss.spec.javax.interceptor.jboss-interceptors-api_1.2_spec) = 1.0.0
Provides:       osgi(org.apache.httpcomponents.httpclient) = 4.5.10
Provides:       osgi(javax.xml) = 1.3.4
Provides:       mvn(jakarta-regexp:jakarta-regexp:pom:) = 1.5
Provides:       mvn(org.apache.maven.doxia:doxia-integration-tools) = 1.9.1
Provides:       mvn(org.apache.maven.shared:maven-plugin-testing-tools:pom:) = 3.3.0
Provides:       mvn(org.apache.maven.shared:maven-mapping:pom:) = 3.0.0
Provides:       mvn(org.apache:apache:pom:) = 21
Provides:       mvn(org.apache.maven:maven-monitor:pom:) = 2.2.1
Provides:       mvn(org.slf4j:slf4j-jdk14::sources:) = 1.7.28
Provides:       mvn(bsh:bsh) = 2.0b6
Provides:       maven-dependency-tree = 3.0.1-3.mbi.20191105.1704.git.df885ca
Provides:       mvn(org.apache.ant:ant-swing:pom:) = 1.10.7
Provides:       mvn(org.codehaus.mojo:mojo-parent:pom:) = 40
Provides:       xmvn-bisect = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.apache.ant:ant-apache-log4j:pom:) = 1.10.7
Provides:       mvn(jdom:jdom) = 1.1.3
Provides:       mvn(biz.aQute.bnd:biz.aQute.bnd.annotation:pom:) = 4.3.0
Provides:       mvn(org.apache.maven:maven-slf4j-provider:pom:) = 3.6.2
Provides:       mvn(org.apache.maven.plugin-tools:maven-script-beanshell:pom:) = 3.6.0
Provides:       osgi-compendium = 7.0.0-4.mbi.20191105.1732.git.4aa8936
Provides:       maven-doxia-sitetools = 1.9.1-2.mbi.20191105.1706.git.9ed7e44
Provides:       maven-plugin-annotations = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(org.testng:testng::jdk15:) = 7.0.0
Provides:       mvn(org.sonatype.sisu.inject:cglib:pom:) = 3.3.0
Provides:       mvn(org.sonatype.plugins:munge-maven-plugin:pom:) = 1.0
Provides:       mvn(biz.aQute:bnd) = 4.3.0
Provides:       mvn(biz.aQute.bnd:bndlib) = 4.3.0
Provides:       guava = 28.1-2.mbi.20191105.1651.git.ca85071
Provides:       mvn(org.easymock:easymock:pom:) = 4.0.2
Provides:       mvn(org.slf4j:slf4j-jcl:pom:) = 1.7.28
Provides:       apache-commons-parent = 49-2.mbi.20191105.1639.git.c121c49
Provides:       mvn(org.eclipse.aether:aether-connector-basic) = 1.4.1
Provides:       mvn(org.apache.httpcomponents:httpcore) = 4.4.12
Provides:       mvn(org.codehaus.plexus:plexus-interpolation) = 1.26
Provides:       osgi(org.xmlunit.xmlunit-assertj) = 2.6.3
Provides:       plexus-archiver = 4.2.1-1.mbi.20191120.1044.git.dc50996
Provides:       mvn(org.slf4j:slf4j-api::sources:) = 1.7.28
Provides:       mvn(org.osgi:org.osgi.core) = 7.0.0
Provides:       mvn(org.sonatype.plexus:plexus-sec-dispatcher:pom:) = 1.4
Provides:       mvn(org.apache.maven.shared:maven-plugin-testing-tools) = 3.3.0
Provides:       mvn(org.apache.ivy:ivy) = 2.5.0~rc1.local.20191105164406
Provides:       mvn(org.objenesis:objenesis-tck:pom:) = 3.1
Provides:       apache-commons-logging = 1.2-15.mbi.20191105.1639.git.c6e4fa7
Provides:       mvn(org.eclipse.sisu:org.eclipse.sisu.inject:pom:) = 0.3.4
Provides:       mvn(jdom:jdom:pom:) = 1.1.3
Provides:       mvn(org.apache.maven:maven-profile:pom:) = 2.2.1
Provides:       ant = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.maven.plugins:maven-compiler-plugin) = 3.8.1
Provides:       xmlunit-assertj = 2.6.3-2.mbi.20191105.1742.git.52471fc
Provides:       jsr-305 = 0-0.24.20130910svn.mbi.20191105.1659.git.70095c8
Provides:       mvn(org.slf4j:slf4j-nop::sources:) = 1.7.28
Provides:       mvn(org.apache.maven.shared:maven-dependency-analyzer:pom:) = 1.11.1
Provides:       mvn(org.apache.maven.plugins:maven-plugin-plugin:pom:) = 3.6.0
Provides:       maven-parent = 33-3.mbi.20191105.1708.git.0da9f41
Provides:       mvn(org.hamcrest:hamcrest-library) = 2.2
Provides:       osgi(net.bytebuddy.byte-buddy) = 1.10.3
Provides:       mvn(org.ow2.asm:asm-all:pom:) = 7.2
Provides:       mvn(commons-cli:commons-cli) = 1.4
Provides:       maven-plugin-testing-harness = 3.3.0-14.mbi.20191105.1708.git.7459d68
Provides:       mvn(org.codehaus.plexus:plexus-compiler-javac:pom:) = 2.8.5
Provides:       mvn(org.codehaus.plexus:plexus-archiver:pom:) = 4.2.1
Provides:       apache-ivy = 2.5.0~rc1-2.mbi.20191105.1639.git.8c8e6f8
Provides:       xmvn-connector-aether = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.apache.httpcomponents:httpcore:pom:) = 4.4.12
Provides:       mvn(commons-logging:commons-logging-api:pom:) = 1.1
Provides:       ant-jdepend = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.maven:maven-model:2.2.1) = 2.2.1
Provides:       mvn(org.apache.maven.plugin-tools:maven-script-beanshell) = 3.6.0
Provides:       mvn(org.codehaus.plexus:plexus-resources) = 1.1.0
Provides:       plexus-classworlds = 2.6.0-3.mbi.20191105.1734.git.3658c50
Provides:       maven-reporting-impl = 3.0.0-6.mbi.20191105.1724.git.fb6991c
Provides:       mvn(org.apache.maven.wagon:wagon-http:pom:shaded:) = 3.3.4
Provides:       osgi(org.junit.platform.reporting) = 1.5.2
Provides:       mvn(apache:xerces-j2:pom:) = 2.11.0
Provides:       mvn(org.ow2.asm:asm-util) = 7.2
Provides:       mvn(org.apache.maven.doxia:doxia-skin-model) = 1.9.1
Provides:       mvn(org.apache.velocity:velocity:pom:) = 1.7
Provides:       mvn(org.apache.maven:maven-artifact:pom:2.0.2) = 2.2.1
Provides:       exec-maven-plugin = 1.6.0-5.mbi.20191105.1646.git.9e6a26d
Provides:       mvn(org.jdom:jdom) = 1.1.3
Provides:       plexus-component-api = 1.0~alpha.15-2.mbi.20191105.1734.git.1ef76d6
Provides:       config(ant-testutil) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.maven.shared:file-management) = 3.0.0
Provides:       mvn(com.sun.mail:android-activation) = 1.6.2
Provides:       mvn(org.hamcrest:hamcrest:pom:) = 2.2
Provides:       mvn(org.apache.maven.surefire:surefire-testng-utils) = 3.0.0.M3
Provides:       mojo-parent = 40-8.mbi.20191105.1729.git.fd29537
Provides:       maven-invoker-plugin = 3.2.1-2.mbi.20191105.1707.git.29846b2
Provides:       mvn(org.apache.maven.skins:maven-skins:pom:) = 33
Provides:       mvn(xalan:xsltc:pom:) = 2.7.2
Provides:       mvn(jayasoft:ivy) = 2.5.0~rc1.local.20191105164406
Provides:       maven-surefire = 3.0.0~M3-4.mbi.20191105.1728.git.c359166
Provides:       mvn(org.apache.maven.doxia:doxia-doc-renderer:pom:) = 1.9.1
Provides:       mvn(org.sonatype.sisu:sisu-guice::no_aop:) = 4.2.2
Provides:       mvn(org.apache.maven.surefire:surefire-testng-utils:pom:) = 3.0.0.M3
Provides:       mvn(qdox:qdox) = 2.0.M10
Provides:       mvn(org.codehaus.plexus:plexus-compiler-api) = 2.8.5
Provides:       mvn(org.apache.maven.surefire:common-junit3:pom:) = 3.0.0.M3
Provides:       mvn(sun.jdk:jconsole) = SYSTEM
Provides:       mvn(org.easymock:easymock-test-java8) = 4.0.2
Provides:       maven-dependency-plugin = 3.1.1-2.mbi.20191105.1704.git.e6b3a71
Provides:       osgi(org.junit.jupiter) = 5.5.2
Provides:       sonatype-plugins-parent = 8-14.mbi.20191105.1740.git.a2c27b0
Provides:       mvn(com.google.inject.extensions:guice-multibindings) = 4.2.2
Provides:       mvn(antlr:antlr) = 2.7.7
Provides:       mvn(org.apache.maven.plugins:maven-antrun-plugin:pom:) = 1.8
Provides:       mvn(org.slf4j:jul-to-slf4j) = 1.7.28
Provides:       maven-shared-plugin-tools-beanshell = 0:3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(org.junit.platform:junit-platform-suite-api) = 1.5.2
Provides:       jboss-parent = 20-6.mbi.20191105.1655.git.9d3ae08
Provides:       mvn(com.sun.mail:mailapi:pom:) = 1.6.2
Provides:       mvn(com.beust:jcommander) = 1.78
Provides:       mvn(org.apache.ant:ant-apache-bsf:pom:) = 1.10.7
Provides:       mvn(org.objenesis:objenesis-parent:pom:) = 3.1
Provides:       mvn(org.sonatype.sisu.inject:guice-jndi) = 4.2.2
Provides:       mvn(org.codehaus.plexus:plexus-compiler:pom:) = 2.8.5
Provides:       mvn(org.sonatype.plexus:plexus-build-api) = 0.0.7
Provides:       slf4j-sources = 1.7.28-2.mbi.20191105.1738.git.96388bb
Provides:       mvn(org.apache.commons:commons-exec) = 1.3
Provides:       ant-xz = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.codehaus.plexus:plexus-velocity) = 1.2
Provides:       mvn(org.apache.maven:maven-plugin-api:pom:) = 3.6.2
Provides:       mvn(org.codehaus.plexus:plexus-compiler-jikes:pom:) = 2.8.5
Provides:       mvn(org.slf4j:jul-to-slf4j::sources:) = 1.7.28
Provides:       maven-doxia-module-latex = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.codehaus.modello:modello-plugin-jdom:pom:) = 1.11
Provides:       mvn(org.apache.maven.surefire:surefire-junit47:pom:) = 3.0.0.M3
Provides:       mvn(org.opentest4j:opentest4j) = 1.2.0
Provides:       mvn(org.junit.platform:junit-platform-engine:pom:) = 1.5.2
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools:pom:) = 3.6.0
Provides:       mvn(org.ow2.asm:asm) = 7.2
Provides:       mvn(javax.inject:javax.inject-tck:pom:) = 1.1.SNAPSHOT
Provides:       mvn(com.jcraft:jsch) = 0.1.55
Provides:       mvn(org.apache.maven:maven-artifact-manager) = 2.2.1
Provides:       mvn(org.apache.maven.resolver:maven-resolver-spi:pom:) = 1.4.1
Provides:       plexus-containers = 2.1.0-1.mbi.20191120.1104.git.38f9b8e
Provides:       mvn(org.sonatype.sisu.inject:guice-assistedinject) = 4.2.2
Provides:       maven-antrun-plugin = 1.8-8.mbi.20191105.1702.git.3278880
Provides:       mvn(org.apache.httpcomponents:httpcomponents-parent:pom:) = 11
Provides:       osgi(org.junit.vintage.engine) = 5.5.2
Provides:       maven-plugin-tools-beanshell = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(cglib:cglib-nodep) = 3.3.0
Provides:       mvn(org.apache.felix:felix-parent:pom:) = 6
Provides:       mvn(org.apache.ant:ant-antlr) = 1.10.7
Provides:       mvn(commons-logging:commons-logging-api) = 1.1
Provides:       mvn(org.jdom:jdom:pom:) = 1.1.3
Provides:       mvn(org.ow2.asm:asm-commons:pom:) = 7.2
Provides:       mvn(org.xmlunit:xmlunit-parent:pom:) = 2.6.3
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-ant:pom:) = 3.6.0
Provides:       mvn(org.apache.maven.plugins:maven-assembly-plugin) = 3.2.0
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-annotations) = 3.6.0
Provides:       mvn(org.apache.maven:maven-settings:pom:2.0.8) = 2.2.1
Provides:       mvn(org.apache.maven.shared:maven-artifact-transfer) = 0.11.0
Provides:       osgi(javax.mail.api) = 1.6.2
Provides:       mvn(org.apache.ant:ant-jsch) = 1.10.7
Provides:       guice-multibindings = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       mvn(org.apache.maven:maven-artifact) = 3.6.2
Provides:       mvn(org.apache.maven:maven-compat) = 3.6.2
Provides:       osgi(org.objectweb.asm.analysis) = 7.2.0
Provides:       mvn(javax.mail:mailapi:pom:) = 1.6.2
Provides:       mvn(net.bytebuddy:byte-buddy-dep:pom:) = 1.10.3
Provides:       maven-filtering = 3.1.1-7.mbi.20191105.1707.git.2688ba1
Provides:       maven-plugin-exec = 1.6.0-5.mbi.20191105.1646.git.9e6a26d
Provides:       mvn(org.vafer:jdependency) = 1.2
Provides:       mvn(org.apache.felix:felix:pom:) = 6
Provides:       opentest4j = 1.2.0-2.mbi.20191105.1730.git.e46fc2e
Provides:       mvn(org.sonatype.sisu:sisu-guice) = 4.2.2
Provides:       mvn(org.mockito:mockito-core:pom:) = 3.1.2
Provides:       mvn(commons-beanutils:commons-beanutils) = 1.9.4
Provides:       maven-artifact-manager = 2.2.1-64.mbi.20191105.1728.git.4c3f570
Provides:       mvn(org.slf4j:slf4j-nop) = 1.7.28
Provides:       ant-apache-xalan2 = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.maven:maven-toolchain:pom:) = 2.2.1
Provides:       mvn(org.apache.maven:maven-model) = 3.6.2
Provides:       mvn(org.apache.maven.doxia:doxia-module-confluence) = 1.9
Provides:       mvn(org.junit.jupiter:junit-jupiter-params:pom:) = 5.5.2
Provides:       mvn(antlr:antlrall) = 2.7.7
Provides:       mvn(org.apache.maven.doxia:doxia-module-xdoc:pom:) = 1.9
Provides:       mvn(org.apache.maven.shared:maven-filtering:pom:) = 3.1.1
Provides:       mvn(biz.aQute.bnd:bnd:pom:) = 4.3.0
Provides:       mvn(org.apache.maven:maven-settings:2.0) = 2.2.1
Provides:       mvn(org.apache.maven.reporting:maven-reporting-api) = 3.0
Provides:       mvn(org.apache.ant:ant-junitlauncher:pom:) = 1.10.7
Provides:       maven-script-beanshell = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(org.apache.commons:commons-lang3:pom:) = 3.9
Provides:       mvn(org.apache.maven:maven-plugin-descriptor:pom:) = 2.2.1
Provides:       mvn(log4j:log4j:1.2.13) = 1.2.17
Provides:       guice-extensions = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       mvn(org.apache.maven:maven-core) = 3.6.2
Provides:       mvn(com.sun.mail:imap) = 1.6.2
Provides:       mvn(org.junit.jupiter:junit-jupiter:pom:) = 5.5.2
Provides:       mvn(org.apache.maven.shared:file-management:pom:) = 3.0.0
Provides:       mvn(org.fedoraproject.xmvn:xmvn-mojo:pom:) = 4.0.0.SNAPSHOT
Provides:       maven-doxia-logging-api = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.apache.ant:ant-jmf:pom:) = 1.10.7
Provides:       mvn(org.codehaus.plexus:plexus-compiler-jikes) = 2.8.5
Provides:       mvn(ant:ant) = 1.10.7
Provides:       osgi(com.google.inject.servlet) = 4.2.2
Provides:       mvn(org.apache.maven:maven-model:pom:2.0) = 2.2.1
Provides:       mvn(org.apache.httpcomponents:httpcore-nio) = 4.4.12
Provides:       mvn(org.apache.maven.doxia:doxia-module-apt:pom:) = 1.9
Provides:       mvn(java_cup:java_cup) = 0.11b
Provides:       maven-plugin-tools-generators = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       config(ant-jsch) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(javax.jms:jms:pom:) = 1.1.1
Provides:       plexus-cipher = 1.7-16.mbi.20191106.1729.git.45dd6de
Provides:       osgi(org.xmlunit.xmlunit-core) = 2.6.3
Provides:       xmvn-connector-ivy = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.apache.maven.surefire:surefire-booter:pom:) = 3.0.0.M3
Provides:       bundled(objectweb-asm)
Provides:       mvn(com.google.inject.extensions:guice-assistedinject) = 4.2.2
Provides:       ant-apache-regexp = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       apache-parent = 21-3.mbi.20191105.1642.git.c38fb68
Provides:       mvn(org.apache.maven:maven-repository-metadata:pom:) = 3.6.2
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-ant) = 3.6.0
Provides:       apache-commons-lang3 = 3.9-3.mbi.20191105.1639.git.0bd4038
Provides:       mvn(org.apache.maven.surefire:surefire-junit-platform) = 3.0.0.M3
Provides:       osgi(com.google.code.atinject.tck) = 1.0.0
Provides:       mvn(org.apache.commons:commons-compress:pom:) = 1.19
Provides:       mvn(org.apache-extras.beanshell:bsh) = 2.0b6
Provides:       ant-commons-logging = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.eclipse.sisu:org.eclipse.sisu.inject) = 0.3.4
Provides:       easymock = 4.0.2-2.mbi.20191105.1646.git.69199fe
Provides:       mvn(net.bytebuddy:byte-buddy-maven-plugin:pom:) = 1.10.3
Provides:       mvn(bsf:bsf) = 2.4.0
Provides:       mvn(org.junit.platform:junit-platform-commons) = 1.5.2
Provides:       mvn(org.codehaus.plexus:plexus-interpolation:pom:) = 1.26
Provides:       mvn(org.hamcrest:hamcrest-core:pom:) = 2.2
Provides:       mvn(org.apache.maven:maven-archiver) = 3.5.0
Provides:       mvn(org.glassfish:pom:pom:) = 8
Provides:       plexus-io = 3.2.0-2.mbi.20191105.1737.git.ac28e9c
Provides:       mvn(isorelax:isorelax:pom:) = 20030108
Provides:       mvn(org.apache.maven.wagon:wagon-provider-api:pom:) = 3.3.4
Provides:       mvn(javax.servlet:javax.servlet-api) = 4.0.1
Provides:       mvn(org.junit.platform:junit-platform-reporting) = 1.5.2
Provides:       forge-parent = 38-13.mbi.20191105.1648.git.9c5652c
Provides:       config(javapackages-local) = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Provides:       mvn(log4j:log4j:pom:1.2.15) = 1.2.17
Provides:       mvn(org.easymock:easymock-test-testng:pom:) = 4.0.2
Provides:       mvn(org.apache.maven.surefire:surefire-grouper) = 3.0.0.M3
Provides:       mvn(org.sonatype.sisu.inject:guice-jmx:pom:) = 4.2.2
Provides:       antlr-tool = 2.7.7-58.mbi.20191105.1638.git.7aa674e
Provides:       mvn(org.apache.ant:ant-testutil) = 1.10.7
Provides:       xmvn-core = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.apache.maven.plugin-testing:maven-plugin-testing-tools:pom:) = 3.3.0
Provides:       aopalliance = 1.0-19.mbi.20191105.1638.git.1359628
Provides:       mvn(org.apache.maven.enforcer:enforcer-api:pom:) = 3.0.0.M2
Provides:       guava-testlib = 28.1-2.mbi.20191105.1651.git.ca85071
Provides:       osgi(com.jcraft.jzlib) = 1.1.3
Provides:       sisu-mojos = 0.3.4-1.mbi.20191106.1725.git.1c71d2b
Provides:       xmvn-resolve = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.testng:testng) = 7.0.0
Provides:       eclipse-filesystem = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Provides:       mvn(biz.aQute.bnd:bnd-maven-plugin:pom:) = 4.3.0
Provides:       mvn(org.apache.maven.wagon:wagon-http-shared) = 3.3.4
Provides:       mvn(org.apache.maven.shared:maven-common-artifact-filters) = 3.1.0
Provides:       maven-shared-dependency-tree = 3.0.1-3.mbi.20191105.1704.git.df885ca
Provides:       mvn(commons-net:commons-net:pom:) = 3.6
Provides:       mvn(org.codehaus.plexus:plexus-java) = 0.9.10
Provides:       mvn(com.sun.mail:gimap:pom:) = 1.6.2
Provides:       mvn(org.eclipse.aether:aether-util) = 1.4.1
Provides:       mvn(org.apache.maven:maven-settings) = 3.6.2
Provides:       mvn(xml-apis:xml-apis-ext:pom:) = 1.3.04
Provides:       mvn(apache:commons-logging:pom:) = 1.2
Provides:       mvn(org.apache.commons:commons-beanutils-bean-collections) = 1.9.4
Provides:       mvn(org.ow2.asm:asm:pom:) = 7.2
Provides:       mvn(org.slf4j:slf4j-jcl) = 1.7.28
Provides:       mvn(apache:commons-logging) = 1.2
Provides:       osgi(org.apache.commons.commons-beanutils) = 1.9.4
Provides:       mvn(org.apache.felix:org.apache.felix.utils:pom:) = 1.11.2
Provides:       mvn(org.apache:apache-incubator-disclaimer-resource-bundle:pom:) = 1.1
Provides:       apiguardian = 1.1.0-2.mbi.20191105.1643.git.758ef21
Provides:       mvn(javax.mail:mail:pom:) = 1.6.2
Provides:       mvn(com.google.inject.extensions:guice-jndi:pom:) = 4.2.2
Provides:       mvn(org.slf4j:slf4j-api:pom:) = 1.7.28
Provides:       mvn(org.apache.maven.doxia:doxia-module-xhtml) = 1.9
Provides:       mvn(org.apache.ant:ant-apache-xalan2) = 1.10.7
Provides:       ant-manual = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.maven.plugin-tools:maven-script:pom:) = 3.6.0
Provides:       mvn(org.apache.maven:maven-model:pom:2.0.6) = 2.2.1
Provides:       mvn(org.fedoraproject.xmvn:xmvn-connector-ivy) = 4.0.0.SNAPSHOT
Provides:       mvn(cglib:cglib-sample:pom:) = 3.3.0
Provides:       maven-wagon = 3.3.4-1.mbi.20191121.0749.git.5d8baf5
Provides:       mvn(org.eclipse.sisu:sisu-maven-plugin:pom:) = 0.3.4
Provides:       mvn(org.apache.commons:commons-beanutils) = 1.9.4
Provides:       mvn(org.eclipse.jetty.orbit:javax.mail.glassfish) = 1.6.2
Provides:       mvn(org.apache.maven.shared:maven-plugin-testing-harness) = 3.3.0
Provides:       mvn(org.codehaus.plexus:plexus-utils) = 3.3.0
Provides:       mvn(javax.annotation:javax.annotation-api) = 1.2
Provides:       mvn(org.apache.maven:maven-settings-builder) = 3.6.2
Provides:       guice-bom = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       osgi(jcl.over.slf4j) = 1.7.28
Provides:       config(ant-apache-bcel) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-api:pom:) = 3.6.0
Provides:       ivy = 2.5.0~rc1-2.mbi.20191105.1639.git.8c8e6f8
Provides:       mvn(com.sun.mail:mailapi) = 1.6.2
Provides:       javamail = 1.6.2-2.mbi.20191105.1654.git.0e31023
Provides:       mvn(log4j:log4j:1.2.14) = 1.2.17
Provides:       mvn(org.apache.maven.surefire:surefire-its:pom:) = 3.0.0.M3
Provides:       mvn(org.apache.maven.shared:maven-common-artifact-filters:pom:) = 3.1.0
Provides:       mvn(commons:commons-compress) = 1.19
Provides:       mvn(org.junit.jupiter:junit-jupiter-api:pom:) = 5.5.2
Provides:       mvn(org.apache.maven.resolver:maven-resolver-spi) = 1.4.1
Provides:       mvn(org.fedoraproject.xmvn:xmvn-resolve) = 4.0.0.SNAPSHOT
Provides:       mvn(org.fusesource:fusesource-pom:pom:) = 1.12
Provides:       mvn(net.sf.jtidy:jtidy) = 8.0.SNAPSHOT
Provides:       mvn(javax.jms:jms) = 1.1.1
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-generators) = 3.6.0
Provides:       mvn(org.osgi:org.osgi.annotation) = 7.0.0
Provides:       mvn(org.junit.platform:junit-platform-launcher) = 1.5.2
Provides:       mvn(org.ow2.asm:asm-util:pom:) = 7.2
Provides:       mvn(org.apache.commons:commons-logging-api:pom:) = 1.1
Provides:       mvn(org.apache.maven:maven-settings:2.0.6) = 2.2.1
Provides:       mvn(biz.aQute.bnd:biz.aQute.bndlib) = 4.3.0
Provides:       mvn(org.eclipse.aether:aether-connector-basic:pom:) = 1.4.1
Provides:       mvn(com.google.inject.extensions:guice-servlet:pom:) = 4.2.2
Provides:       mvn(org.osgi:osgi.core:pom:) = 7.0.0
Provides:       univocity-parsers = 2.8.3-2.mbi.20191105.1741.git.6cc5466
Provides:       maven-file-management = 1:3.0.0-7.mbi.20191105.1706.git.fc42ff5
Provides:       mvn(org.apache.maven.doxia:doxia-sink-api:pom:) = 1.9
Provides:       mvn(org.apache.ant:ant-commons-net:pom:) = 1.10.7
Provides:       osgi(org.apache.maven.resolver.util) = 1.4.1
Provides:       mvn(log4j:log4j:pom:1.2.14) = 1.2.17
Provides:       mvn(junit:junit) = 4.12
Provides:       mvn(jakarta.enterprise:jakarta.enterprise.cdi-api:pom:) = 2.0.1
Provides:       osgi(org.tukaani.xz) = 1.8
Provides:       mvn(org.apache.maven.doxia:doxia-logging-api:pom:) = 1.9
Provides:       mvn(org.sonatype.sisu.inject:guice-assistedinject:pom:) = 4.2.2
Provides:       mvn(xml-resolver:xml-resolver:pom:) = 1.2
Provides:       mvn(org.sonatype.plexus:plexus-sec-dispatcher) = 1.4
Provides:       mvn(xalan:xalan:pom:) = 2.7.2
Provides:       geronimo-annotation = 1.0-25.mbi.20191105.1649.git.0c10115
Provides:       mvn(org.apache.ant:ant-junitlauncher) = 1.10.7
Provides:       mvn(org.xmlunit:xmlunit-placeholders:pom:) = 2.6.3
Provides:       mvn(org.apache.maven:maven-plugin-registry:pom:) = 2.2.1
Provides:       mvn(commons-logging:commons-logging-adapters) = 1.2
Provides:       mvn(com.google.inject.extensions:guice-assistedinject:pom:) = 4.2.2
Provides:       plexus-languages = 0.9.10-5.mbi.20191105.1737.git.5e87be4
Provides:       mvn(org.apache.maven.plugin-testing:maven-plugin-testing-tools) = 3.3.0
Provides:       mvn(org.apache.ivy:ivy:pom:) = 2.5.0~rc1.local.20191105164406
Provides:       mvn(org.apache.maven:maven-artifact:pom:) = 3.6.2
Provides:       mvn(org.apache.commons:commons-jxpath) = 1.3
Provides:       mvn(org.apache.ant:ant-xz) = 1.10.7
Provides:       maven-resources-plugin = 3.1.0-5.mbi.20191105.1725.git.bfae53f
Provides:       plexus-compiler-extras = 2.8.5-3.mbi.20191105.1734.git.2388113
Provides:       mvn(org.apache.maven:maven-settings:pom:2.0.2) = 2.2.1
Provides:       mvn(org.osgi:osgi.annotation:pom:) = 7.0.0
Provides:       mvn(org.apache.maven:maven-settings:2.0.8) = 2.2.1
Provides:       osgi(org.apache.commons.commons-logging) = 1.2.0
Provides:       mvn(org.apache.maven.shared:maven-shared-components:pom:) = 33
Provides:       osgi(org.codehaus.plexus.classworlds) = 2.6.0
Provides:       mvn(org.sonatype.plexus:plexus-cipher) = 1.7
Provides:       mvn(com.google.inject.extensions:guice-jndi) = 4.2.2
Provides:       osgi(com.univocity.parsers) = 2.8.3
Provides:       mvn(org.xmlunit:xmlunit-matchers:pom:) = 2.6.3
Provides:       mvn(xalan:xalan) = 2.7.2
Provides:       mvn(org.apache.maven.shared:maven-doxia-tools:pom:) = 1.9.1
Provides:       mvn(log4j:log4j:pom:1.2.13) = 1.2.17
Provides:       guice-throwingproviders = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       ant-apache-resolver = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.jboss.weld:weld-parent:pom:) = 39
Provides:       mvn(org.apache.maven:maven-settings-builder:pom:) = 3.6.2
Provides:       mvn(org.apache.maven:maven-profile) = 2.2.1
Provides:       mvn(javax.mail:mailapi) = 1.6.2
Provides:       mvn(org.apache.maven.wagon:wagon-provider-api) = 3.3.4
Provides:       mvn(org.junit.jupiter:junit-jupiter-migrationsupport) = 5.5.2
Provides:       mvn(org.codehaus.modello:modello-core:pom:) = 1.11
Provides:       mvn(org.apache.maven:maven-core:pom:) = 3.6.2
Provides:       byte-buddy-agent = 1.10.3-1.mbi.20191121.1621.git.b106f94
Provides:       mvn(org.apache.maven.shared:maven-invoker) = 3.0.1
Provides:       mvn(org.apache.maven:maven-plugin-registry) = 2.2.1
Provides:       mvn(org.xmlunit:xmlunit-matchers) = 2.6.3
Provides:       mvn(regexp:regexp) = 1.5
Provides:       osgi(org.apache.commons.cli) = 1.4.0
Provides:       glassfish-servlet-api = 4.0.1-2.mbi.20191105.1650.git.2207bad
Provides:       mvn(org.codehaus.plexus:plexus-compiler-csharp) = 2.8.5
Provides:       mvn(org.apache:apache-jar-resource-bundle:pom:) = 1.4
Provides:       mvn(org.codehaus.modello:modello-core) = 1.11
Provides:       mvn(plexus:plexus-utils:pom:) = 3.3.0
Provides:       plexus-pom = 5.1-2.mbi.20191105.1737.git.d44cf21
Provides:       mvn(org.apache.maven:maven-artifact:pom:2.2.1) = 2.2.1
Provides:       java_cup = 1:0.11b-10.mbi.20191105.1654.git.e2f04fb
Provides:       mvn(commons-jxpath:commons-jxpath:pom:) = 1.3
Provides:       mvn(org.eclipse.aether:aether:pom:) = 1.4.1
Provides:       mvn(org.apache.maven:maven-parent:pom:) = 33
Provides:       mvn(com.sun.mail:pop3) = 1.6.2
Provides:       maven-test-tools = 3.3.0-14.mbi.20191105.1708.git.7459d68
Provides:       mvn(ant:ant:pom:) = 1.10.7
Provides:       mvn(org.apache.ant:ant:pom:) = 1.10.7
Provides:       mvn(org.apache.maven:maven-settings:2.0.7) = 2.2.1
Provides:       maven-settings = 2.2.1-64.mbi.20191105.1728.git.4c3f570
Provides:       mvn(org.apache.maven.plugins:maven-shade-plugin) = 3.2.1
Provides:       mvn(org.apache.maven.enforcer:enforcer-rules) = 3.0.0.M2
Provides:       xerces-j2-scripts = 2.12.0-4.mbi.20191105.1741.git.67d57f8
Provides:       xmvn-install = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.slf4j:slf4j-log4j12) = 1.7.28
Provides:       mvn(org.sonatype.plexus:plexus-build-api:pom:) = 0.0.7
Provides:       xmvn-api = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.sonatype.sisu.inject:guice-grapher:pom:) = 4.2.2
Provides:       log4j12 = 1.2.17-24.mbi.20191105.1700.git.322654f
Provides:       mvn(com.google.guava:failureaccess) = 1.0.1
Provides:       config(ant-commons-net) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       geronimo-specs = 1.6-27.mbi.20191105.1650.git.ecf1d47
Provides:       mvn(org.apache.maven.plugins:maven-invoker-plugin) = 3.2.1
Provides:       mvn(org.apache.maven.surefire:surefire-junit3:pom:) = 3.0.0.M3
Provides:       mvn(org.codehaus.mojo:exec-maven-plugin) = 1.6.0
Provides:       maven-surefire-plugin = 3.0.0~M3-4.mbi.20191105.1728.git.c359166
Provides:       junit5 = 5.5.2-3.mbi.20191105.1659.git.ca54c4e
Provides:       mvn(bsh:bsh:pom:) = 2.0b6
Provides:       xml-commons = 1.4.01-27.mbi.20191105.1742.git.5a0d310
Provides:       maven-doxia-sink-api = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-tools-generators:pom:) = 3.6.0
Provides:       mvn(org.codehaus.plexus:plexus-component-metadata) = 2.1.0
Provides:       mvn(org.apache.commons:commons-lang3) = 3.9
Provides:       mvn(commons-beanutils:commons-beanutils-core:pom:) = 1.9.4
Provides:       mvn(org.apache.maven.doxia:doxia-skin-model:pom:) = 1.9.1
Provides:       mvn(org.hamcrest:hamcrest-core) = 2.2
Provides:       aqute-bndlib = 4.3.0-2.mbi.20191105.1643.git.4ceb7fb
Provides:       maven-doxia-test-docs = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       ant-lib = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.maven:maven-settings:2.2.1) = 2.2.1
Provides:       mvn(org.apache.ant:ant-jdepend) = 1.10.7
Provides:       config(ant-junit) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       osgi(org.junit.platform.runner) = 1.5.2
Provides:       weld-parent = 39-2.mbi.20191105.1741.git.cfd940f
Provides:       osgi(org.junit.platform.engine) = 1.5.2
Provides:       mvn(org.apache.maven.reporting:maven-reporting-impl:pom:) = 3.0.0
Provides:       mvn(org.codehaus.mojo:javacc-maven-plugin) = 2.6
Provides:       mvn(org.codehaus.plexus:plexus-container-default) = 2.1.0
Provides:       mvn(org.slf4j:jcl-over-slf4j) = 1.7.28
Provides:       mvn(com.sun.mail:pop3:pom:) = 1.6.2
Provides:       mvn(org.sonatype.plugins:sisu-maven-plugin) = 0.3.4
Provides:       mvn(com.google.code.findbugs:jsr305) = 0.1.SNAPSHOT
Provides:       mvn(org.junit.platform:junit-platform-reporting:pom:) = 1.5.2
Provides:       mvn(org.apache.commons:commons-logging) = 1.2
Provides:       mvn(org.apache.maven.doxia:doxia:pom:) = 1.9
Provides:       aqute-bnd = 4.3.0-2.mbi.20191105.1643.git.4ceb7fb
Provides:       junit = 4.12-11.mbi.20191105.1659.git.d0f7b6e
Provides:       mvn(org.apache.maven.surefire:common-java5) = 3.0.0.M3
Provides:       mvn(net.bytebuddy:byte-buddy-maven-plugin) = 1.10.3
Provides:       mvn(org.apache.maven:maven-model:2.0) = 2.2.1
Provides:       mvn(com.google.guava:failureaccess:pom:) = 1.0.1
Provides:       osgi(org.apache.xml.serializer) = 2.7.1
Provides:       mvn(org.apache.maven.surefire:maven-surefire-common:pom:) = 3.0.0.M3
Provides:       mvn(org.apiguardian:apiguardian-api) = 1.1.0
Provides:       mvn(org.codehaus.plexus:plexus-containers:pom:) = 2.1.0
Provides:       mvn(org.apache.maven.surefire:common-junit4:pom:) = 3.0.0.M3
Provides:       osgi(org.junit.jupiter.api) = 5.5.2
Provides:       mvn(org.beanshell:bsh:pom:) = 2.0b6
Provides:       mvn(org.apache.maven.plugins:maven-dependency-plugin:pom:) = 3.1.1
Provides:       mvn(org.fedoraproject.xmvn:xmvn-mojo) = 4.0.0.SNAPSHOT
Provides:       mvn(org.jdom:jdom2-contrib:pom:) = 2.0.6
Provides:       javacc-maven-plugin = 2.6-27.mbi.20191105.1654.git.584b6a3
Provides:       jboss-interceptors-1.2-api = 1.0.0-11.mbi.20191105.1656.git.8faf99f
Provides:       mvn(org.apache.ant:ant-commons-net) = 1.10.7
Provides:       mvn(org.codehaus.plexus:plexus-io:pom:) = 3.2.0
Provides:       maven-plugin-build-helper = 1.9.1-10.mbi.20191105.1707.git.ac62f3e
Provides:       mvn(log4j:log4j:1.2.16) = 1.2.17
Provides:       mvn(net.sf.jtidy:jtidy:pom:) = 8.0.SNAPSHOT
Provides:       mvn(org.mockito:mockito-core) = 3.1.2
Provides:       mvn(org.apache.maven.surefire:common-junit48:pom:) = 3.0.0.M3
Provides:       mvn(org.apache.maven.plugins:maven-remote-resources-plugin) = 1.6.0
Provides:       sonatype-oss-parent = 7-16.mbi.20191105.1739.git.9ec81e7
Provides:       mvn(org.apache.maven.doxia:doxia-module-xhtml5) = 1.9
Provides:       osgi(javax.servlet-api) = 4.0.0
Provides:       mvn(de.jflex:jflex:pom:) = 1.7.0
Provides:       mvn(org.apache.maven.resolver:maven-resolver-connector-basic:pom:) = 1.4.1
Provides:       mvn(commons-io:commons-io:pom:) = 2.6
Provides:       mvn(org.slf4j:slf4j-simple:pom:) = 1.7.28
Provides:       jaxen = 1.2.0-2.mbi.20191105.1655.git.d775466
Provides:       maven-shared-incremental = 1.1-16.mbi.20191105.1726.git.2350b53
Provides:       jdependency = 1.2-4.mbi.20191105.1658.git.bfcd3a8
Provides:       config(ant-jmf) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.maven:maven-artifact:2.2.1) = 2.2.1
Provides:       mvn(org.apache.maven.surefire:maven-surefire-common) = 3.0.0.M3
Provides:       mvn(org.apache.maven.plugins:maven-surefire-plugin:pom:) = 3.0.0.M3
Provides:       mvn(org.apache.maven.surefire:surefire-junit47) = 3.0.0.M3
Provides:       maven-shared-plugin-tools-ant = 0:3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(org.apache.maven.shared:maven-shared-utils:pom:) = 3.2.1
Provides:       mvn(org.apache.maven:maven-resolver-provider) = 3.6.2
Provides:       osgi(com.google.inject.throwingproviders) = 4.2.2
Provides:       mvn(cglib:cglib-full) = 3.3.0
Provides:       mvn(plexus:plexus-component-factories:pom:) = 1.0.alpha.11
Provides:       jvnet-parent = 5-2.mbi.20191105.1700.git.69ecfdf
Provides:       mvn(cglib:cglib-parent:pom:) = 3.3.0
Provides:       beust-jcommander = 1.78-2.mbi.20191105.1644.git.c52486e
Provides:       mvn(org.codehaus.plexus:plexus-component-api) = 1.0.alpha.15
Provides:       mvn(org.apache.bsf:bsf:pom:) = 2.4.0
Provides:       mvn(org.apache.maven.doxia:doxia-core) = 1.9
Provides:       mvn(commons-cli:commons-cli:pom:) = 1.4
Provides:       mvn(org.glassfish.build:spec-version-maven-plugin) = 1.2
Provides:       mvn(org.eclipse.jetty.orbit:javax.annotation) = 1.0
Provides:       mvn(biz.aQute.bnd:aQute.libg:pom:) = 4.3.0
Provides:       mvn(org.jsoup:jsoup:pom:) = 1.12.1
Provides:       mvn(org.apache.ant:ant-apache-resolver) = 1.10.7
Provides:       mvn(org.apache.ant:ant-apache-oro:pom:) = 1.10.7
Provides:       osgi(org.testng) = 7.0.0
Provides:       mvn(org.apache.felix:maven-bundle-plugin) = 4.2.1
Provides:       plexus-interpolation = 1.26-2.mbi.20191105.1737.git.f1e9baa
Provides:       mvn(org.apache.httpcomponents:httpcomponents-core:pom:) = 4.4.12
Provides:       mvn(org.apache.maven.surefire:surefire-testng) = 3.0.0.M3
Provides:       mvn(org.apache.maven.doxia:doxia-module-xdoc) = 1.9
Provides:       mvn(org.apache.maven:maven-slf4j-provider) = 3.6.2
Provides:       maven-common-artifact-filters = 3.1.0-2.mbi.20191105.1703.git.f0c0e52
Provides:       ant-apache-oro = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       xmlunit-matchers = 2.6.3-2.mbi.20191105.1742.git.52471fc
Provides:       mvn(org.apache.maven:maven-monitor) = 2.2.1
Provides:       mvn(org.apache.maven.resolver:maven-resolver-connector-basic) = 1.4.1
Provides:       mvn(commons-codec:commons-codec) = 1.13
Provides:       mvn(org.osgi:osgi.cmpn) = 7.0.0
Provides:       maven-surefire-provider-junit5 = 3.0.0~M3-4.mbi.20191105.1728.git.c359166
Provides:       mvn(commons-io:commons-io) = 2.6
Provides:       mvn(org.codehaus.plexus:plexus-compiler-j2objc) = 2.8.5
Provides:       mvn(org.apache.maven:maven-model:pom:2.0.7) = 2.2.1
Provides:       maven-failsafe-plugin = 3.0.0~M3-4.mbi.20191105.1728.git.c359166
Provides:       maven-shade-plugin = 3.2.1-2.mbi.20191105.1726.git.3e4b9e3
Provides:       mvn(org.osgi:org.osgi.core:pom:) = 7.0.0
Provides:       mvn(org.codehaus.modello:modello-plugin-xml) = 1.11
Provides:       mvn(xerces:xerces:pom:) = 2.11.0
Provides:       mvn(org.codehaus.plexus:plexus-resources:pom:) = 1.1.0
Provides:       mvn(org.apache.httpcomponents:project:pom:) = 11
Provides:       mvn(org.apache.maven.plugins:maven-compiler-plugin:pom:) = 3.8.1
Provides:       mvn(org.ow2.asm:asm-analysis) = 7.2
Provides:       mvn(org.jboss.spec.javax.interceptor:jboss-interceptors-api_1.2_spec) = 1.0.0.Final
Provides:       ant-antlr = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       guice-parent = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       mvn(org.eclipse.aether:aether-transport-wagon:pom:) = 1.4.1
Provides:       maven-assembly-plugin = 3.2.0-1.mbi.20191120.1509.git.5e9cb32
Provides:       mvn(org.opentest4j:opentest4j:pom:) = 1.2.0
Provides:       mvn(org.slf4j:slf4j-api) = 1.7.28
Provides:       plexus-compiler = 2.8.5-3.mbi.20191105.1734.git.2388113
Provides:       mvn(org.apache.felix:org.apache.felix.utils) = 1.11.2
Provides:       maven-doxia-module-xhtml5 = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.apache.maven.plugin-testing:maven-test-tools) = 3.3.0
Provides:       mvn(org.eclipse.jetty.orbit:javax.servlet) = 4.0.1
Provides:       mvn(jayasoft:ivy:xml:) = 2.5.0~rc1.local.20191105164406
Provides:       osgi(org.xmlunit.xmlunit-matchers) = 2.6.3
Provides:       osgi(osgi.cmpn) = 7.0.0
Provides:       maven-dependency-analyzer = 1.11.1-2.mbi.20191105.1703.git.9e0fca5
Provides:       mvn(org.codehaus.plexus:plexus-bsh-factory:pom:) = 1.0.alpha.7
Provides:       mvn(org.apache.maven:maven-model:pom:) = 3.6.2
Provides:       glassfish-master-pom = 8-13.mbi.20191105.1651.git.59228df
Provides:       apache-commons-collections-testframework = 3.2.2-13.mbi.20191105.1638.git.674a125
Provides:       maven-plugin-tools-api = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(org.apache.bsf:bsf) = 2.4.0
Provides:       mvn(org.apache.maven.surefire:common-junit3) = 3.0.0.M3
Provides:       mvn(org.apache.maven.shared:maven-script-interpreter) = 1.2
Provides:       mvn(org.apache.xbean:xbean-reflect) = 4.14
Provides:       mvn(org.apache.maven.wagon:wagon-providers:pom:) = 3.3.4
Provides:       mvn(org.apache.maven.plugins:maven-plugin-plugin) = 3.6.0
Provides:       mvn(org.apache:apache-resource-bundles:pom:) = 2
Provides:       mvn(org.hamcrest:hamcrest-all:pom:) = 2.2
Provides:       osgi(org.apache.commons.commons-io) = 2.6.0
Provides:       mvn(org.jsr-305:jsr-305:pom:) = 0.1.SNAPSHOT
Provides:       mvn(org.apache.maven.doxia:doxia-module-confluence:pom:) = 1.9
Provides:       mvn(org.codehaus.plexus:plexus-classworlds:pom:) = 2.6.0
Provides:       mvn(org.xmlunit:xmlunit-legacy) = 2.6.3
Provides:       mvn(org.xmlunit:xmlunit-placeholders) = 2.6.3
Provides:       mvn(org.apache.maven.plugins:maven-clean-plugin) = 3.1.0
Provides:       mvn(org.apache.maven.wagon:wagon-file:pom:) = 3.3.4
Provides:       mvn(com.google.inject:guice::no_aop:) = 4.2.2
Provides:       osgi(org.codehaus.plexus.interpolation) = 1.26.0
Provides:       spice-parent = 26-10.mbi.20191105.1741.git.d8ab0e0
Provides:       mvn(org.apache.maven.doxia:doxia-site-renderer) = 1.9.1
Provides:       mvn(biz.aQute.bnd:bndlib:pom:) = 4.3.0
Provides:       mvn(org.apache.maven:maven-artifact:pom:2.0.6) = 2.2.1
Provides:       mvn(biz.aQute.bnd:aQute.libg) = 4.3.0
Provides:       mvn(org.apache.maven:maven-model:pom:2.0.2) = 2.2.1
Provides:       mvn(org.apache.maven:maven-artifact:2.0) = 2.2.1
Provides:       mvn(net.sf.cglib:cglib) = 3.3.0
Provides:       mvn(org.apache.commons:commons-parent:pom:) = 49
Provides:       mvn(org.sonatype.sisu:sisu-inject-plexus) = 0.3.4
Provides:       mvn(org.apache.maven.shared:maven-verifier) = 1.6
Provides:       modello = 1.11-2.mbi.20191105.1729.git.02fb9c0
Provides:       mvn(org.apache.maven.surefire:surefire:pom:) = 3.0.0.M3
Provides:       maven-profile = 2.2.1-64.mbi.20191105.1728.git.4c3f570
Provides:       mvn(org.apache.ant:ant-junit4) = 1.10.7
Provides:       jcl-over-slf4j = 1.7.28-2.mbi.20191105.1738.git.96388bb
Provides:       config(ant-apache-bsf) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.slf4j:log4j-over-slf4j) = 1.7.28
Provides:       mvn(org.objenesis:objenesis-tck) = 3.1
Provides:       mvn(velocity:velocity:pom:) = 1.7
Provides:       mvn(org.apache.maven.shared:maven-doxia-tools) = 1.9.1
Provides:       config(ant-swing) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       maven-project = 2.2.1-64.mbi.20191105.1728.git.4c3f570
Provides:       osgi(java_cup) = 0.11.0
Provides:       mvn(org.apache.maven.plugins:maven-plugins:pom:) = 33
Provides:       mvn(org.slf4j:slf4j-jcl::sources:) = 1.7.28
Provides:       mvn(org.apache.maven.doxia:doxia-sitetools:pom:) = 1.9.1
Provides:       mvn(org.apache.maven.doxia:doxia-test-docs) = 1.9
Provides:       glassfish-legal = 1.1-13.mbi.20191105.1650.git.09478f5
Provides:       xmvn = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.junit.jupiter:junit-jupiter-engine) = 5.5.2
Provides:       xalan-j2 = 2.7.2-2.mbi.20191105.1741.git.cdb7c0f
Provides:       mvn(org.apache.maven:maven-plugin-descriptor) = 2.2.1
Provides:       mvn(com.google.inject.extensions:guice-grapher:pom:) = 4.2.2
Provides:       jansi = 1.18-3.mbi.20191105.1654.git.1b5987f
Provides:       regexp = 1:1.5-28.mbi.20191105.1737.git.6be9f67
Provides:       javamail-monolithic = 1.6.2-2.mbi.20191105.1654.git.0e31023
Provides:       osgi(org.apache.commons.lang3) = 3.9.0
Provides:       mvn(xalan:xsltc) = 2.7.2
Provides:       mvn(org.apache.ant:ant-apache-resolver:pom:) = 1.10.7
Provides:       mvn(org.apache.geronimo.specs:geronimo-annotation_1.2_spec) = 1.0
Provides:       mvn(org.apache.maven:maven-model:2.0.8) = 2.2.1
Provides:       plexus-sec-dispatcher = 1.4-28.mbi.20191105.1737.git.d19d527
Provides:       mvn(org.apache.commons:commons-io) = 2.6
Provides:       mvn(org.mockito:mockito-all) = 3.1.2
Provides:       osgi(com.sun.mail.logging-mailhandler) = 1.6.2
Provides:       mvn(org.slf4j:slf4j-simple) = 1.7.28
Provides:       jdom = 1.1.3-19.mbi.20191105.1658.git.7b444ea
Provides:       mvn(org.fedoraproject.xmvn:xmvn-install) = 4.0.0.SNAPSHOT
Provides:       osgi(org.apache.commons.commons-logging.api) = 1.2.0
Provides:       mvn(org.apache.maven.resolver:maven-resolver-api) = 1.4.1
Provides:       mvn(org.eclipse.aether:aether-spi:pom:) = 1.4.1
Provides:       config(ant-junit5) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.maven.shared:maven-invoker:pom:) = 3.0.1
Provides:       mvn(com.google.inject.extensions:guice-jmx) = 4.2.2
Provides:       config(ant-commons-logging) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.codehaus.plexus:plexus-compiler-manager:pom:) = 2.8.5
Provides:       mvn(javax.servlet:servlet-api) = 4.0.1
Provides:       mvn(org.sonatype.sisu.inject:guice-throwingproviders:pom:) = 4.2.2
Provides:       mvn(org.sonatype.sisu.inject:guice-multibindings) = 4.2.2
Provides:       config(maven-lib) = 1:3.6.2-2.mbi.20191106.1729.git.9f25715
Provides:       xmvn-parent-pom = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.codehaus.modello:modello:pom:) = 1.11
Provides:       osgi(slf4j.jdk14) = 1.7.28
Provides:       mvn(org.mockito:mockito-all:pom:) = 3.1.2
Provides:       osgi(com.google.inject.grapher) = 4.2.2
Provides:       maven-artifact = 2.2.1-64.mbi.20191105.1728.git.4c3f570
Provides:       mvn(org.jdom:jdom2-contrib) = 2.0.6
Provides:       velocity-manual = 1.7-26.mbi.20191105.1741.git.d7016da
Provides:       mvn(org.apache.maven.shared:maven-shared-incremental:pom:) = 1.1
Provides:       mvn(org.apache.felix:maven-bundle-plugin:pom:) = 4.2.1
Provides:       maven-plugin-registry = 2.2.1-64.mbi.20191105.1728.git.4c3f570
Provides:       mvn(org.eclipse.aether:aether-transport-wagon) = 1.4.1
Provides:       mvn(org.ow2.asm:asm-tree) = 7.2
Provides:       maven-doxia-module-xhtml = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.apache.maven.doxia:doxia-decoration-model) = 1.9.1
Provides:       mvn(org.apache.maven:maven-plugin-api) = 3.6.2
Provides:       mvn(org.apache.maven.plugin-tools:maven-plugin-annotations) = 3.6.0
Provides:       mvn(org.codehaus.modello:modello-plugin-xpp3:pom:) = 1.11
Provides:       mvn(org.apache.maven.doxia:doxia-site-renderer:pom:) = 1.9.1
Provides:       mvn(org.ow2.asm:asm-debug-all:pom:) = 7.2
Provides:       mvn(org.apache.geronimo.specs:geronimo-annotation_1.2_spec:pom:) = 1.0
Provides:       mvn(org.fedoraproject.xmvn:xmvn-subst) = 4.0.0.SNAPSHOT
Provides:       mvn(org.apache.maven:maven-settings:2.0.2) = 2.2.1
Provides:       mvn(org.sonatype.sisu.inject:cglib) = 3.3.0
Provides:       osgi(slf4j.simple) = 1.7.28
Provides:       mvn(biz.aQute.bnd:bnd-maven-plugin::sources:) = 4.3.0
Provides:       mvn(org.apache.maven.surefire:surefire-grouper:pom:) = 3.0.0.M3
Provides:       ant-commons-net = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       plexus-containers-component-metadata = 2.1.0-1.mbi.20191120.1104.git.38f9b8e
Provides:       mvn(org.apache.maven.shared:maven-plugin-testing:pom:) = 3.3.0
Provides:       maven-surefire-provider-junit = 3.0.0~M3-4.mbi.20191105.1728.git.c359166
Provides:       xmlunit = 2.6.3-2.mbi.20191105.1742.git.52471fc
Provides:       velocity = 1.7-26.mbi.20191105.1741.git.d7016da
Provides:       maven-artifact-resolver = 1:1.0-20.mbi.20191105.1703.git.d697e81
Provides:       osgi(org.objectweb.asm.commons) = 7.2.0
Provides:       mvn(org.apache.maven:maven-artifact:2.0.6) = 2.2.1
Provides:       osgi(javax.inject) = 1.0.0
Provides:       osgi(com.sun.mail.javax.mail) = 1.6.2
Provides:       mvn(org.sonatype.sisu.inject:guice-servlet) = 4.2.2
Provides:       ant-junit5 = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.jdom:jdom2-junit:pom:) = 2.0.6
Provides:       mvn(org.sonatype.sisu.inject:extensions-parent:pom:) = 4.2.2
Provides:       osgi(org.easymock) = 4.0.2
Provides:       antlr-static = 2.7.7-58.mbi.20191105.1638.git.7aa674e
Provides:       mvn(org.sonatype.sisu.inject:guice-grapher) = 4.2.2
Provides:       mvn(org.apache.ant:ant-jmf) = 1.10.7
Provides:       mvn(log4j:log4j:pom:1.2.17) = 1.2.17
Provides:       config(ant-jdepend) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(antlr:antlrall:pom:) = 2.7.7
Provides:       atinject-tck = 1-30.20100611svn86.mbi.20191105.1644.git.7f42990
Provides:       mvn(org.apache.maven:maven-model:2.0.2) = 2.2.1
Provides:       osgi(org.apache.regexp) = 1.5.0
Provides:       mvn(org.codehaus.modello:modello-plugin-stax) = 1.11
Provides:       mvn(org.apache.maven.plugins:maven-enforcer-plugin:pom:) = 3.0.0.M2
Provides:       plexus-component-factories-pom = 1.0~alpha.11-2.mbi.20191105.1734.git.f792432
Provides:       mvn(org.apache.maven:maven-settings:pom:2.0.6) = 2.2.1
Provides:       mvn(org.eclipse.aether:aether-util:pom:) = 1.4.1
Provides:       mvn(org.codehaus.plexus:plexus-archiver) = 4.2.1
Provides:       mvn(org.hamcrest:hamcrest-all) = 2.2
Provides:       mvn(org.apache.maven:maven-settings:pom:2.0) = 2.2.1
Provides:       osgi(org.w3c.dom.svg) = 1.1.0
Provides:       mvn(commons-beanutils:commons-beanutils-bean-collections:pom:) = 1.9.4
Provides:       mvn(org.sonatype.sisu:sisu-guice:pom:) = 4.2.2
Provides:       mvn(org.apache.ant:ant-antlr:pom:) = 1.10.7
Provides:       xmvn-mojo = 4.0.0~20191028.da67577-2.mbi.20191120.0726.git.b099142
Provides:       mvn(org.apache.maven.resolver:maven-resolver-transport-wagon) = 1.4.1
Provides:       java-headless = 1:11
Provides:       apache-commons-codec = 1.13-2.mbi.20191105.1638.git.e2fb8b7
Provides:       osgi(org.apache.bcel) = 6.4.1
Provides:       mvn(commons-beanutils:commons-beanutils-bean-collections) = 1.9.4
Provides:       config(ant-imageio) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.codehaus.mojo:build-helper-maven-plugin) = 1.9.1
Provides:       mvn(org.apache.maven:maven-aether-provider:pom:) = 3.6.2
Provides:       ant-apache-bcel = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       easymock3 = 4.0.2-2.mbi.20191105.1646.git.69199fe
Provides:       mvn(org.hamcrest:hamcrest-library:pom:) = 2.2
Provides:       osgi(org.apache.commons.commons-codec) = 1.13.0
Provides:       maven-doxia-module-xdoc = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.eclipse.jetty.orbit:javax.annotation:pom:) = 1.0
Provides:       cglib = 3.3.0-2.mbi.20191105.1646.git.d742c6c
Provides:       mvn(org.slf4j:log4j-over-slf4j::sources:) = 1.7.28
Provides:       osgi(com.google.guava) = 28.1.0
Provides:       mvn(org.apache.ivy:ivy:xml:) = 2.5.0~rc1.local.20191105164406
Provides:       mvn(org.apache.maven:maven-model-builder:pom:) = 3.6.2
Provides:       mvn(org.apache.maven.plugins:maven-jar-plugin) = 3.2.0
Provides:       mvn(org.codehaus.plexus:plexus:pom:) = 5.1
Provides:       mvn(qdox:qdox:pom:) = 2.0.M10
Provides:       qdox = 2.0~M10-2.mbi.20191107.1400.git.d82dca5
Provides:       mvn(xml-resolver:xml-resolver) = 1.2
Provides:       jflex = 1.7.0-2.mbi.20191105.1658.git.0f7ff11
Provides:       ant-testutil = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(isorelax:isorelax) = 20030108
Provides:       config(ant-apache-xalan2) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       osgi(org.apache.maven.resolver.impl) = 1.4.1
Provides:       mvn(org.jsr-305:ri:pom:) = 0.1.SNAPSHOT
Provides:       mvn(org.apache.maven.shared:maven-artifact-resolver:pom:) = 1.0
Provides:       objectweb-pom = 1.5-9.mbi.20191105.1730.git.235ac87
Provides:       mvn(org.junit.vintage:junit-vintage-engine) = 5.5.2
Provides:       mvn(org.eclipse.aether:aether-impl) = 1.4.1
Provides:       mvn(org.eclipse.aether:aether-impl:pom:) = 1.4.1
Provides:       mvn(org.apache.xbean:xbean-reflect:pom:) = 4.14
Provides:       mvn(org.apache.maven.doxia:doxia-module-xhtml5:pom:) = 1.9
Provides:       mvn(org.apache.maven.surefire:common-junit48) = 3.0.0.M3
Provides:       mvn(org.sonatype.plexus:plexus-cipher:pom:) = 1.7
Provides:       mvn(org.codehaus.modello:modello-plugin-xdoc:pom:) = 1.11
Provides:       osgi(org.apache.log4j) = 1.2.17
Provides:       bcel = 6.4.1-2.mbi.20191105.1644.git.07a57a9
Provides:       mvn(classworlds:classworlds) = 2.6.0
Provides:       mvn(org.apache.maven.doxia:doxia-module-fml) = 1.9
Provides:       mvn(org.codehaus.plexus:plexus-velocity:pom:) = 1.2
Provides:       mvn(bsh:bsh-bsf) = 2.0b6
Provides:       mvn(org.codehaus.plexus:plexus-component-api:pom:) = 1.0.alpha.15
Provides:       ant-imageio = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(com.sun.mail:gimap) = 1.6.2
Provides:       mvn(commons-collections:commons-collections:pom:) = 3.2.2
Provides:       mvn(biz.aQute.bnd:biz.aQute.bnd.annotation) = 4.3.0
Provides:       osgi(jaxen) = 1.2.0
Provides:       mvn(org.apache:apache-jar-resource-bundle) = 1.4
Provides:       osgi(com.jcraft.jsch) = 0.1.54
Provides:       xml-commons-jaxp-1.3-apis = 1.4.01-27.mbi.20191105.1742.git.5a0d310
Provides:       mvn(com.sun.mail:android-activation:pom:) = 1.6.2
Provides:       mvn(jaxen:jaxen:pom:) = 1.2.0
Provides:       mvn(com.google.inject.extensions:guice-grapher) = 4.2.2
Provides:       mvn(jdepend:jdepend) = 2.9.1
Provides:       mvn(xml-apis:xml-apis) = 2.0.2
Provides:       mvn(org.apache.geronimo.specs:specs-parent:pom:) = 1.6
Provides:       junit-manual = 4.12-11.mbi.20191105.1659.git.d0f7b6e
Provides:       osgi(org.apache.ivy) = 2.5.0~rc1
Provides:       mvn(org.beanshell:bsh) = 2.0b6
Provides:       mvn(org.codehaus.modello:modello-plugin-dom4j:pom:) = 1.11
Provides:       mvn(org.apache.maven:maven-repository-metadata) = 3.6.2
Provides:       mvn(com.thoughtworks.qdox:qdox:pom:) = 2.0.M10
Provides:       mvn(commons-jxpath:commons-jxpath) = 1.3
Provides:       guice-jndi = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       mvn(org.fusesource.jansi:jansi) = 1.18
Provides:       mvn(org.apache.maven.plugins:maven-remote-resources-plugin:pom:) = 1.6.0
Provides:       mvn(org.apache.ant:ant-apache-bcel:pom:) = 1.10.7
Provides:       mvn(bcel:bcel:pom:) = 6.4.1
Provides:       mvn(org.apache.ant:ant-parent:pom:) = 1.10.7
Provides:       mvn(org.fedoraproject.xmvn:xmvn-install:pom:) = 4.0.0.SNAPSHOT
Provides:       mvn(org.fedoraproject.xmvn:xmvn-tools:pom:) = 4.0.0.SNAPSHOT
Provides:       mvn(org.apache.maven.doxia:doxia-module-rtf) = 1.9
Provides:       config(ant-antlr) = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(apache:bcel) = 6.4.1
Provides:       maven-plugin-tools-java = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(xerces:xercesImpl:pom:) = 2.11.0
Provides:       mvn(org.tukaani:xz) = 1.8
Provides:       mvn(org.apache.ant:ant-javamail:pom:) = 1.10.7
Provides:       mvn(org.apache.maven.plugins:maven-invoker-plugin:pom:) = 3.2.1
Provides:       osgi(javax.mail-api) = 1.6.2
Provides:       mvn(org.eclipse.sisu:org.eclipse.sisu.plexus) = 0.3.4
Provides:       atinject = 1-30.20100611svn86.mbi.20191105.1644.git.7f42990
Provides:       mvn(net.bytebuddy:byte-buddy:pom:) = 1.10.3
Provides:       mvn(com.google.guava:guava:pom:) = 28.1.jre
Provides:       mvn(org.apache.maven.shared:maven-test-tools) = 3.3.0
Provides:       antlr-manual = 2.7.7-58.mbi.20191105.1638.git.7aa674e
Provides:       mvn(org.fusesource.jansi:jansi-project:pom:) = 1.18
Provides:       mvn(org.apache.maven.surefire:surefire-api:pom:) = 3.0.0.M3
Provides:       mvn(commons-logging:commons-logging:pom:) = 1.2
Provides:       mvn(org.apache.maven.doxia:doxia-integration-tools:pom:) = 1.9.1
Provides:       mvn(org.apache.maven.doxia:doxia-module-fml:pom:) = 1.9
Provides:       xml-commons-resolver = 1.2-28.mbi.20191105.1742.git.5ae1f46
Provides:       objectweb-asm = 7.2-2.mbi.20191105.1729.git.9eb75fb
Provides:       xerces-j2-demo = 2.12.0-4.mbi.20191105.1741.git.67d57f8
Provides:       mvn(com.sun:tools) = SYSTEM
Provides:       maven-doxia-core = 1.9-2.mbi.20191107.1335.git.6d7623a
Provides:       mvn(org.apache.maven.surefire:surefire-api) = 3.0.0.M3
Provides:       assertj-core = 3.14.0-1.mbi.20191120.1506.git.2669100
Provides:       xbean = 4.14-3.mbi.20191105.1741.git.e5c1de6
Provides:       mvn(log4j:log4j:pom:1.2.12) = 1.2.17
Provides:       maven-surefire-provider-testng = 3.0.0~M3-4.mbi.20191105.1728.git.c359166
Provides:       ant-jmf = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.apache.commons:commons-cli) = 1.4
Provides:       osgi(org.objectweb.asm.tree) = 7.2.0
Provides:       osgi(com.sun.mail.pop3) = 1.6.2
Provides:       javax.mail
Provides:       mvn(org.apache.maven:maven-artifact-manager:pom:) = 2.2.1
Provides:       osgi(org.apache.commons.commons-jxpath) = 1.3.0
Provides:       mvn(org.apache.ant:ant-nodeps:pom:) = 1.10.7
Provides:       mvn(org.apache.maven.plugins:maven-jar-plugin:pom:) = 3.2.0
Provides:       mvn(org.codehaus.plexus:plexus-container-default:pom:) = 2.1.0
Provides:       osgi(org.apache.maven.resolver.transport.wagon) = 1.4.1
Provides:       osgi(slf4j.jcl) = 1.7.28
Provides:       ant-swing = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       osgi(org.junit.platform.commons) = 1.5.2
Provides:       mvn(org.xmlunit:xmlunit-assertj) = 2.6.3
Provides:       maven-toolchain = 2.2.1-64.mbi.20191105.1728.git.4c3f570
Provides:       mvn(javax.annotation:jsr250-api:pom:) = 1.0
Provides:       mvn(org.apache.maven.doxia:doxia-module-latex:pom:) = 1.9
Provides:       mvn(org.codehaus.modello:modello-test:pom:) = 1.11
Provides:       osgi(com.google.inject.assistedinject) = 4.2.2
Provides:       mvn(org.apache.velocity:velocity) = 1.7
Provides:       mvn(org.apache.maven.shared:maven-reporting-api:pom:) = 3.0
Provides:       mvn(org.apache.maven:maven-settings:pom:2.0.7) = 2.2.1
Provides:       osgi(org.xmlunit.xmlunit-legacy) = 2.6.3
Provides:       mvn(org.codehaus.modello:modello-plugin-sax) = 1.11
Provides:       mvn(org.apache.ant:ant-apache-bsf) = 1.10.7
Provides:       mvn(org.apache.ant:ant-testutil:pom:) = 1.10.7
Provides:       mvn(com.sun.mail:smtp:pom:) = 1.6.2
Provides:       jtidy = 2:1.0-0.32.20101207svn1261.mbi.20191105.1659.git.25d139b
Provides:       mvn(org.apache.maven:maven-artifact:pom:2.0.8) = 2.2.1
Provides:       guice-grapher = 4.2.2-3.mbi.20191105.1651.git.54302a1
Provides:       mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness) = 3.3.0
Provides:       mvn(com.google.inject.extensions:guice-jmx:pom:) = 4.2.2
Provides:       mvn(org.eclipse.sisu:sisu-maven-plugin) = 0.3.4
Provides:       osgi(org.junit.jupiter.engine) = 5.5.2
Provides:       mvn(org.apache.maven.surefire:surefire-junit4:pom:) = 3.0.0.M3
Provides:       mvn(org.apache.ant:ant-xz:pom:) = 1.10.7
Provides:       osgi(slf4j.nop) = 1.7.28
Provides:       mvn(org.hamcrest:hamcrest) = 2.2
Provides:       mvn(org.apache.maven.reporting:maven-reporting-impl) = 3.0.0
Provides:       mvn(org.apache.maven.enforcer:enforcer-api) = 3.0.0.M2
Provides:       mvn(com.google.inject.extensions:guice-throwingproviders:pom:) = 4.2.2
Provides:       mvn(org.apache.ant:ant-swing) = 1.10.7
Provides:       antlr-C++ = 2.7.7-58.mbi.20191105.1638.git.7aa674e
Provides:       maven-plugin-tools-ant = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(org.codehaus.plexus:plexus-compiler-javac) = 2.8.5
Provides:       mvn(org.codehaus.mojo:build-helper-maven-plugin:pom:) = 1.9.1
Provides:       maven-plugin-tools-javadocs = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(apache:ant) = 1.10.7
Provides:       mvn(org.junit.jupiter:junit-jupiter-engine:pom:) = 5.5.2
Provides:       mvn(org.apache.bcel:bcel:pom:) = 6.4.1
Provides:       mvn(org.sonatype.sisu.inject:guice-servlet:pom:) = 4.2.2
Provides:       osgi(com.google.inject) = 4.2.2
Provides:       mvn(com.google.code.findbugs:jsr305:pom:) = 0.1.SNAPSHOT
Provides:       maven-plugin-plugin = 3.6.0-3.mbi.20191105.1708.git.8dd1e50
Provides:       mvn(org.easymock:easymock-test-java8:pom:) = 4.0.2
Provides:       osgi(osgi.core) = 7.0.0
Provides:       mvn(org.glassfish:legal) = 1.1
Provides:       jdepend = 2.9.1-20.mbi.20191105.1656.git.ab16eb6
Provides:       slf4j-jdk14 = 1.7.28-2.mbi.20191105.1738.git.96388bb
Provides:       mvn(org.fedoraproject.xmvn:xmvn-resolve:pom:) = 4.0.0.SNAPSHOT
Provides:       osgi(org.apache.xalan) = 2.7.1
Provides:       mvn(bcel:bcel) = 6.4.1
Provides:       mvn(org.apache.maven.resolver:maven-resolver:pom:) = 1.4.1
Provides:       mvn(org.apache.httpcomponents:httpcomponents-client:pom:) = 4.5.10
Provides:       mvn(org.apache.maven:maven-embedder:pom:) = 3.6.2
Provides:       mvn(org.apache.maven.shared:maven-shared-incremental) = 1.1
Provides:       mvn(org.apache.maven.doxia:doxia-logging-api) = 1.9
Provides:       osgi(org.junit.platform.launcher) = 1.5.2
Provides:       mvn(org.apache.maven:maven-model:pom:2.0.8) = 2.2.1
Provides:       mvn(biz.aQute.bnd:biz.aQute.bnd:pom:) = 4.3.0
Provides:       cdi-api = 2.0.1-2.mbi.20191105.1646.git.4f61245
Provides:       bundled(slf4j) = 1.7.28
Provides:       bsh-utils = 2.0~b6-3.mbi.20191105.1645.git.b1ff550
Provides:       mvn(org.apache.maven:maven-artifact:pom:2.0) = 2.2.1
Provides:       osgi(org.junit.platform.suite.api) = 1.5.2
Provides:       osgi(slf4j.log4j12) = 1.7.28
Provides:       osgi(org.jdom) = 1.1.2
Provides:       mvn(org.junit.jupiter:junit-jupiter-migrationsupport:pom:) = 5.5.2
Provides:       ant-apache-log4j = 1.10.7-2.mbi.20191108.1419.git.5832a44
Provides:       mvn(org.slf4j:slf4j-site::sources:) = 1.7.28
Provides:       mvn(commons-collections:commons-collections-testframework) = 3.2.2
Provides:       osgi(org.codehaus.plexus.utils) = 3.3.0
Provides:       mvn(jayasoft:ivy:pom:) = 2.5.0~rc1.local.20191105164406
Provides:       mvn(com.google.guava:guava) = 28.1.jre
Provides:       bnd-maven-plugin = 4.3.0-2.mbi.20191105.1643.git.4ceb7fb
Provides:       mvn(org.apache.maven.shared:maven-shared-io:pom:) = 3.0.0
Provides:       config(javapackages-tools) = 5.3.1-6.mbi.20191105.1655.git.27c16c2
Provides:       osgi(org.apache.geronimo.specs.geronimo-jms_1.1_spec) = 1.1.1
Provides:       mvn(org.codehaus.modello:modello-plugin-sax:pom:) = 1.11
Provides:       mvn(org.slf4j:jcl-over-slf4j::sources:) = 1.7.28
Provides:       mvn(org.codehaus.plexus:plexus-compiler-j2objc:pom:) = 2.8.5
Provides:       mvn(org.slf4j:log4j-over-slf4j:pom:) = 1.7.28
Provides:       jdom2 = 2.0.6-14.mbi.20191105.1658.git.13d138c
Provides:       mvn(com.google.inject.extensions:guice-throwingproviders) = 4.2.2
Provides:       apache-commons-exec = 1.3-10.mbi.20191105.1638.git.cb97d17
Provides:       maven-enforcer-plugin = 3.0.0~M2-2.mbi.20191105.1706.git.535295d
Provides:       maven-compiler-plugin = 3.8.1-2.mbi.20191105.1703.git.95cc31f
Provides:       mvn(org.apache.commons:commons-beanutils-core:pom:) = 1.9.4
Provides:       mvn(org.apache.maven:maven-model:2.0.7) = 2.2.1
Provides:       mvn(commons-logging:commons-logging) = 1.2
Provides:       mvn(org.fedoraproject.xmvn:xmvn-core:pom:) = 4.0.0.SNAPSHOT
Provides:       mvn(org.fedoraproject.xmvn:xmvn-api) = 4.0.0.SNAPSHOT
Provides:       mvn(javax.inject:javax.inject) = 1
Provides:       mvn(com.sun.mail:imap:pom:) = 1.6.2
Provides:       mvn(org.apache.maven.surefire:surefire-logger-api:pom:) = 3.0.0.M3
Provides:       mvn(org.codehaus.modello:modello-test) = 1.11

%description
%{summary}.

%install
cd %{buildroot}
mkdir -p usr/bin usr/lib usr/lib64

rpm2cpio %SOURCE0 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE1 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE2 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE3 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE4 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE5 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE6 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE8 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE9 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE10 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE11 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE12 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE13 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE14 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE15 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE16 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE17 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE18 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE19 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE20 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE21 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE22 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE23 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE24 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE25 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE26 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE27 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE28 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE30 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE31 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE32 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE33 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE34 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE35 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE36 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE37 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE38 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE39 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE40 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE41 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE42 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE43 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE44 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE45 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE46 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE47 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE48 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE49 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE50 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE51 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE52 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE53 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE54 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE55 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE56 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE57 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE58 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE59 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE60 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE61 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE62 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE63 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE64 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE65 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE66 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE67 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE68 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE69 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE70 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE71 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE72 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE73 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE74 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE75 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE76 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE77 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE78 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE79 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE80 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE81 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE82 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE83 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE84 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE85 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE86 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE87 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE88 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE89 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE90 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE91 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE92 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE93 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE94 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE95 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE96 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE97 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE98 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE99 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE100 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE101 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE102 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE103 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE104 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE105 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE106 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE107 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE108 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE109 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE110 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE111 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE112 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE113 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE114 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE115 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE116 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE117 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE118 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE119 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE120 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE121 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE122 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE123 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE124 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE125 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE126 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE127 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE128 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE129 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE130 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE131 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE132 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE133 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE134 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE135 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE136 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE137 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE138 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE139 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE140 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE141 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE142 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE143 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE144 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE145 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE146 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE147 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE148 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE149 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE150 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE151 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE152 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE153 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE154 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE155 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE156 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE157 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE158 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE159 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE160 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE161 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE162 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE163 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE164 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE165 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE166 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE167 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE168 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE169 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE170 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE171 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE172 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE173 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE174 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE175 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE176 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE177 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE178 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE179 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE180 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE181 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE182 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE183 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE184 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE185 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE186 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE187 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE188 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE189 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE190 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE191 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE192 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE193 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE194 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE195 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE196 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE197 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE198 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE199 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE200 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE201 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE202 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE203 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE204 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE205 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE206 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE207 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE208 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE209 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE210 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE211 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE212 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE213 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE214 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE215 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE216 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE217 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE218 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE219 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE220 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE221 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE222 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE223 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE224 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE225 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE226 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE227 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE228 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE229 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE230 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE231 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE232 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE233 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE234 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE235 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE236 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE237 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE238 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE239 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE240 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE241 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE242 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE243 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE244 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE245 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE246 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE247 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE248 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE249 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE250 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE251 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE252 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE253 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE254 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE255 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE256 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE257 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE258 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE259 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE260 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE261 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE262 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE263 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE264 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE265 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE266 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE267 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE268 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE269 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE270 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE271 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE272 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE273 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE274 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE275 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE276 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE277 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE278 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE279 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE280 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE281 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE282 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE283 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE284 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE285 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE286 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE287 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE288 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE289 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE290 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE291 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE292 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE293 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE294 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE295 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE296 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE297 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE298 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE299 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE300 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE301 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE302 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE303 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE304 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE305 | cpio --no-absolute-filenames -idm
rpm2cpio %SOURCE306 | cpio --no-absolute-filenames -idm

%files -n javapackages-tools
/
%attr(555,root,root) %dir /
%attr(555,root,root) %dir /usr/bin
%attr(555,root,root) %dir /usr/lib
%attr(555,root,root) %dir /usr/lib64

%changelog
